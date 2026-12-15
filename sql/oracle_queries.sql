-- ============================================================================
-- ShopSphere Product Return and Refund Analysis
-- 14 Oracle-Compatible Analytical SQL Queries
-- ============================================================================

-- ----------------------------------------------------------------------------
-- Query 1: Total Return Volume and Refund Exposure by Category
-- Business Question: Which product categories generate the highest return volume and refund exposure?
-- Expected Output Columns: Product_Category, Total_Return_Requests, Returned_Units, Total_Refund_INR
-- ----------------------------------------------------------------------------
SELECT
    Product_Category,
    COUNT(Return_ID) AS Total_Return_Requests,
    SUM(Quantity) AS Returned_Units,
    SUM(CASE WHEN Refund_Status = 'Completed' THEN Refund_Amount ELSE 0 END) AS Total_Refund_INR
FROM FACT_PRODUCT_RETURN
GROUP BY Product_Category
ORDER BY Total_Return_Requests DESC;
-- Explanation: Aggregates return requests, units, and completed refund INR by category.

-- ----------------------------------------------------------------------------
-- Query 2: Average and Median Refund Amount by Customer Segment
-- Business Question: How do average and median completed refund amounts vary by customer segment?
-- Expected Output Columns: Customer_Segment, Completed_Refunds, Avg_Refund_INR, Median_Refund_INR
-- ----------------------------------------------------------------------------
SELECT
    Customer_Segment,
    COUNT(Return_ID) AS Completed_Refunds,
    ROUND(AVG(Refund_Amount), 2) AS Avg_Refund_INR,
    ROUND(MEDIAN(Refund_Amount), 2) AS Median_Refund_INR
FROM FACT_PRODUCT_RETURN
WHERE Refund_Status = 'Completed'
GROUP BY Customer_Segment
ORDER BY Avg_Refund_INR DESC;
-- Explanation: Uses Oracle MEDIAN() and AVG() on completed refunds across customer tiers.

-- ----------------------------------------------------------------------------
-- Query 3: Return Rate by Product Category
-- Business Question: What is the unit return rate for each product category?
-- Expected Output Columns: Product_Category, Sold_Units, Returned_Units, Return_Rate_Pct
-- ----------------------------------------------------------------------------
SELECT
    p.Product_Category,
    SUM(o.Total_Units) AS Sold_Units,
    NVL(SUM(f.Quantity), 0) AS Returned_Units,
    ROUND((NVL(SUM(f.Quantity), 0) / NULLIF(SUM(o.Total_Units), 0)) * 100, 2) AS Return_Rate_Pct
FROM DIM_ORDER o
JOIN DIM_PRODUCT p ON o.Primary_Product_ID = p.Product_ID
LEFT JOIN FACT_PRODUCT_RETURN f ON o.Order_ID = f.Order_ID
GROUP BY p.Product_Category
ORDER BY Return_Rate_Pct DESC;
-- Explanation: Joins DIM_ORDER and DIM_PRODUCT with LEFT JOIN to FACT_PRODUCT_RETURN for accurate denominators.

-- ----------------------------------------------------------------------------
-- Query 4: Monthly Return and Refund Trend
-- Business Question: How do return requests and completed refunds evolve monthly?
-- Expected Output Columns: Year_Month, Return_Requests, Completed_Refund_INR
-- ----------------------------------------------------------------------------
SELECT
    TO_CHAR(Return_Date, 'YYYY-MM') AS Year_Month,
    COUNT(Return_ID) AS Return_Requests,
    SUM(CASE WHEN Refund_Status = 'Completed' THEN Refund_Amount ELSE 0 END) AS Completed_Refund_INR
FROM FACT_PRODUCT_RETURN
GROUP BY TO_CHAR(Return_Date, 'YYYY-MM')
ORDER BY Year_Month;
-- Explanation: Groups return volume and completed refunds by calendar month.

-- ----------------------------------------------------------------------------
-- Query 5: Top 5 and Bottom 5 Products by Return Volume using RANK()
-- Business Question: Which individual SKUs experience the highest and lowest return counts?
-- Expected Output Columns: Product_ID, Product_Name, Product_Category, Return_Count, High_Rank, Low_Rank
-- ----------------------------------------------------------------------------
WITH Product_Returns AS (
    SELECT
        p.Product_ID,
        p.Product_Name,
        p.Product_Category,
        COUNT(f.Return_ID) AS Return_Count
    FROM DIM_PRODUCT p
    LEFT JOIN FACT_PRODUCT_RETURN f ON p.Product_ID = f.Product_ID
    GROUP BY p.Product_ID, p.Product_Name, p.Product_Category
),
Ranked_Products AS (
    SELECT
        Product_ID,
        Product_Name,
        Product_Category,
        Return_Count,
        RANK() OVER (ORDER BY Return_Count DESC) AS High_Rank,
        RANK() OVER (ORDER BY Return_Count ASC) AS Low_Rank
    FROM Product_Returns
)
SELECT Product_ID, Product_Name, Product_Category, Return_Count, High_Rank, Low_Rank
FROM Ranked_Products
WHERE High_Rank <= 5 OR Low_Rank <= 5
ORDER BY Return_Count DESC;
-- Explanation: Uses CTE and RANK() window function to surface both top-5 and bottom-5 products.

-- ----------------------------------------------------------------------------
-- Query 6: Regional Return and Logistics Hub Analysis
-- Business Question: Which Indian regions and city tiers drive the highest return volume and delays?
-- Expected Output Columns: Region, City_Tier, Return_Requests, Total_Refund_INR, Avg_Days_To_Refund
-- ----------------------------------------------------------------------------
SELECT
    r.Region,
    r.City_Tier,
    COUNT(f.Return_ID) AS Return_Requests,
    SUM(CASE WHEN f.Refund_Status = 'Completed' THEN f.Refund_Amount ELSE 0 END) AS Total_Refund_INR,
    ROUND(AVG(CASE WHEN f.Refund_Status = 'Completed' THEN f.Days_To_Refund END), 2) AS Avg_Days_To_Refund
FROM FACT_PRODUCT_RETURN f
JOIN DIM_REGION r ON f.Region_ID = r.Region_ID
GROUP BY r.Region, r.City_Tier
ORDER BY Return_Requests DESC;
-- Explanation: Joins DIM_REGION to evaluate return volume and refund turnaround by zone and city tier.

-- ----------------------------------------------------------------------------
-- Query 7: Return Reason Distribution & Controllability
-- Business Question: Which return reasons contribute most to returns, and are they controllable?
-- Expected Output Columns: Return_Reason, Reason_Category, Is_Controllable, Return_Count, Share_Pct
-- ----------------------------------------------------------------------------
SELECT
    rr.Return_Reason,
    rr.Reason_Category,
    rr.Is_Controllable,
    COUNT(f.Return_ID) AS Return_Count,
    ROUND(COUNT(f.Return_ID) * 100.0 / SUM(COUNT(f.Return_ID)) OVER (), 2) AS Share_Pct
FROM FACT_PRODUCT_RETURN f
JOIN DIM_RETURN_REASON rr ON f.Reason_ID = rr.Reason_ID
GROUP BY rr.Return_Reason, rr.Reason_Category, rr.Is_Controllable
ORDER BY Return_Count DESC;
-- Explanation: Calculates percentage share of each return reason using window SUM().

-- ----------------------------------------------------------------------------
-- Query 8: Refund Processing Status & Return Approval Breakdown
-- Business Question: What is the distribution of Refund_Status across Return_Status outcomes?
-- Expected Output Columns: Return_Status, Refund_Status, Request_Count, Total_Amount_INR
-- ----------------------------------------------------------------------------
SELECT
    Return_Status,
    Refund_Status,
    COUNT(Return_ID) AS Request_Count,
    SUM(Refund_Amount) AS Total_Amount_INR
FROM FACT_PRODUCT_RETURN
GROUP BY Return_Status, Refund_Status
ORDER BY Return_Status, Request_Count DESC;
-- Explanation: Cross-tabulates primary and secondary outcome states.

-- ----------------------------------------------------------------------------
-- Query 9: Product Return Concentration Analysis using CTE (Top 20% SKUs)
-- Business Question: What share of total returns is concentrated in the top 20% of returned products?
-- Expected Output Columns: Tier, SKU_Count, Total_Returns, Return_Share_Pct
-- ----------------------------------------------------------------------------
WITH SKU_Stats AS (
    SELECT
        Product_ID,
        COUNT(Return_ID) AS Return_Count,
        NTILE(5) OVER (ORDER BY COUNT(Return_ID) DESC) AS Quintile
    FROM FACT_PRODUCT_RETURN
    GROUP BY Product_ID
)
SELECT
    CASE WHEN Quintile = 1 THEN 'Top 20% SKUs' ELSE 'Remaining 80% SKUs' END AS Tier,
    COUNT(Product_ID) AS SKU_Count,
    SUM(Return_Count) AS Total_Returns,
    ROUND(SUM(Return_Count) * 100.0 / SUM(SUM(Return_Count)) OVER (), 2) AS Return_Share_Pct
FROM SKU_Stats
GROUP BY CASE WHEN Quintile = 1 THEN 'Top 20% SKUs' ELSE 'Remaining 80% SKUs' END;
-- Explanation: Applies NTILE(5) inside a CTE to quantify Pareto return concentration.

-- ----------------------------------------------------------------------------
-- Query 10: Month-over-Month Return Growth using LAG()
-- Business Question: What is the month-over-month percentage growth in return requests?
-- Expected Output Columns: Year_Month, Return_Requests, Prev_Month_Returns, MoM_Growth_Pct
-- ----------------------------------------------------------------------------
WITH Monthly_Counts AS (
    SELECT
        TO_CHAR(Return_Date, 'YYYY-MM') AS Year_Month,
        COUNT(Return_ID) AS Return_Requests
    FROM FACT_PRODUCT_RETURN
    GROUP BY TO_CHAR(Return_Date, 'YYYY-MM')
)
SELECT
    Year_Month,
    Return_Requests,
    LAG(Return_Requests) OVER (ORDER BY Year_Month) AS Prev_Month_Returns,
    ROUND(
        ((Return_Requests - LAG(Return_Requests) OVER (ORDER BY Year_Month))
        / NULLIF(LAG(Return_Requests) OVER (ORDER BY Year_Month), 0)) * 100, 2
    ) AS MoM_Growth_Pct
FROM Monthly_Counts
ORDER BY Year_Month;
-- Explanation: Uses LAG() window function to compute monthly return growth safely.

-- ----------------------------------------------------------------------------
-- Query 11: Above-Average Return Categories using Subquery
-- Business Question: Which product categories exceed the overall average category return count?
-- Expected Output Columns: Product_Category, Return_Requests, Completed_Refund_INR
-- ----------------------------------------------------------------------------
SELECT
    Product_Category,
    COUNT(Return_ID) AS Return_Requests,
    SUM(CASE WHEN Refund_Status = 'Completed' THEN Refund_Amount ELSE 0 END) AS Completed_Refund_INR
FROM FACT_PRODUCT_RETURN
GROUP BY Product_Category
HAVING COUNT(Return_ID) > (
    SELECT AVG(Cat_Count)
    FROM (
        SELECT COUNT(Return_ID) AS Cat_Count
        FROM FACT_PRODUCT_RETURN
        GROUP BY Product_Category
    )
)
ORDER BY Return_Requests DESC;
-- Explanation: Uses HAVING with a nested scalar subquery to filter above-average categories.

-- ----------------------------------------------------------------------------
-- Query 12: Refund Processing Performance by Sales Channel & Condition
-- Business Question: Which sales channels and product conditions experience the slowest refund turnaround?
-- Expected Output Columns: Sales_Channel, Product_Condition, Completed_Refunds, Avg_Days_To_Refund, Max_Days_To_Refund
-- ----------------------------------------------------------------------------
SELECT
    Sales_Channel,
    Product_Condition,
    COUNT(Return_ID) AS Completed_Refunds,
    ROUND(AVG(Days_To_Refund), 2) AS Avg_Days_To_Refund,
    MAX(Days_To_Refund) AS Max_Days_To_Refund
FROM FACT_PRODUCT_RETURN
WHERE Refund_Status = 'Completed'
GROUP BY Sales_Channel, Product_Condition
HAVING COUNT(Return_ID) >= 20
ORDER BY Avg_Days_To_Refund DESC;
-- Explanation: Pinpoints operational bottlenecks in refund turnaround across channel and condition.

-- ----------------------------------------------------------------------------
-- Query 13: Supplier Quality & Defect Performance
-- Business Question: Which suppliers generate the highest defect-related returns and refund exposure?
-- Expected Output Columns: Supplier, Total_Returns, Defect_Returns, Defect_Share_Pct, Refund_Exposure_INR
-- ----------------------------------------------------------------------------
SELECT
    Supplier,
    COUNT(Return_ID) AS Total_Returns,
    SUM(CASE WHEN Return_Reason IN ('Defective Product', 'Missing Components') THEN 1 ELSE 0 END) AS Defect_Returns,
    ROUND(
        SUM(CASE WHEN Return_Reason IN ('Defective Product', 'Missing Components') THEN 1 ELSE 0 END) * 100.0
        / NULLIF(COUNT(Return_ID), 0), 2
    ) AS Defect_Share_Pct,
    SUM(CASE WHEN Refund_Status = 'Completed' THEN Refund_Amount ELSE 0 END) AS Refund_Exposure_INR
FROM FACT_PRODUCT_RETURN
GROUP BY Supplier
ORDER BY Defect_Returns DESC;
-- Explanation: Evaluates supplier quality risk using conditional aggregation.

-- ----------------------------------------------------------------------------
-- Query 14: ROW_NUMBER() vs RANK() Comparison on Regional Refund Exposure
-- Business Question: How do states rank by total refund exposure when ties are handled via ROW_NUMBER vs RANK?
-- Expected Output Columns: Region, State, Total_Refund_INR, Row_Num, Rank_Pos
-- ----------------------------------------------------------------------------
WITH State_Exposure AS (
    SELECT
        r.Region,
        r.State,
        SUM(CASE WHEN f.Refund_Status = 'Completed' THEN f.Refund_Amount ELSE 0 END) AS Total_Refund_INR
    FROM FACT_PRODUCT_RETURN f
    JOIN DIM_REGION r ON f.Region_ID = r.Region_ID
    GROUP BY r.Region, r.State
)
SELECT
    Region,
    State,
    Total_Refund_INR,
    ROW_NUMBER() OVER (ORDER BY Total_Refund_INR DESC) AS Row_Num,
    RANK() OVER (ORDER BY Total_Refund_INR DESC) AS Rank_Pos
FROM State_Exposure
ORDER BY Total_Refund_INR DESC;
-- Explanation: Contrasts ROW_NUMBER() and RANK() over state-level refund exposure.
