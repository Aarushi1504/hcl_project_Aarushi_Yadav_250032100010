-- ============================================================================
-- ShopSphere Product Return and Refund Analysis
-- Reusable Oracle Analytical Views
-- ============================================================================

-- View 1: Executive KPI Summary by Category
CREATE OR REPLACE VIEW VW_CATEGORY_RETURN_SUMMARY AS
SELECT
    p.Product_Category,
    NVL(SUM(o.Total_Units), 0) AS Sold_Units,
    NVL(SUM(f.Quantity), 0) AS Returned_Units,
    COUNT(f.Return_ID) AS Total_Return_Requests,
    ROUND(
        CASE WHEN NVL(SUM(o.Total_Units), 0) > 0
             THEN (NVL(SUM(f.Quantity), 0) / SUM(o.Total_Units)) * 100
             ELSE 0 END, 2
    ) AS Return_Rate_Pct,
    NVL(SUM(CASE WHEN f.Refund_Status = 'Completed' THEN f.Refund_Amount ELSE 0 END), 0) AS Total_Completed_Refund_INR,
    ROUND(AVG(CASE WHEN f.Refund_Status = 'Completed' THEN f.Days_To_Refund END), 2) AS Avg_Days_To_Refund
FROM DIM_ORDER o
JOIN DIM_PRODUCT p ON o.Primary_Product_ID = p.Product_ID
LEFT JOIN FACT_PRODUCT_RETURN f ON o.Order_ID = f.Order_ID
GROUP BY p.Product_Category;

-- View 2: Monthly Return and Refund Trend
CREATE OR REPLACE VIEW VW_MONTHLY_RETURN_TREND AS
SELECT
    TO_CHAR(f.Return_Date, 'YYYY-MM') AS Year_Month,
    COUNT(f.Return_ID) AS Return_Requests,
    SUM(f.Quantity) AS Returned_Units,
    SUM(CASE WHEN f.Refund_Status = 'Completed' THEN f.Refund_Amount ELSE 0 END) AS Completed_Refund_INR,
    ROUND(AVG(f.Days_To_Return), 2) AS Avg_Days_To_Return,
    ROUND(AVG(CASE WHEN f.Refund_Status = 'Completed' THEN f.Days_To_Refund END), 2) AS Avg_Days_To_Refund
FROM FACT_PRODUCT_RETURN f
GROUP BY TO_CHAR(f.Return_Date, 'YYYY-MM');

-- View 3: Supplier Quality Scorecard
CREATE OR REPLACE VIEW VW_SUPPLIER_PERFORMANCE AS
SELECT
    f.Supplier,
    COUNT(f.Return_ID) AS Total_Returns,
    SUM(CASE WHEN f.Return_Reason IN ('Defective Product', 'Missing Components') THEN 1 ELSE 0 END) AS Quality_Defect_Returns,
    SUM(CASE WHEN f.Refund_Status = 'Completed' THEN f.Refund_Amount ELSE 0 END) AS Refund_Exposure_INR,
    ROUND(AVG(CASE WHEN f.Refund_Status = 'Completed' THEN f.Days_To_Refund END), 2) AS Avg_Days_To_Refund
FROM FACT_PRODUCT_RETURN f
GROUP BY f.Supplier;
