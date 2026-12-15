-- ============================================================================
-- ShopSphere Product Return and Refund Analysis
-- Oracle Data Loading & Post-Load Validation Script
-- ============================================================================
-- Load order (parent dimensions first, then fact table):
--   1. data/clean/dim_region.csv         -> DIM_REGION
--   2. data/clean/dim_date.csv           -> DIM_DATE
--   3. data/clean/dim_return_reason.csv  -> DIM_RETURN_REASON
--   4. data/clean/dim_product.csv        -> DIM_PRODUCT
--   5. data/clean/dim_customer.csv       -> DIM_CUSTOMER
--   6. data/clean/dim_order.csv          -> DIM_ORDER
--   7. data/clean/fact_product_return.csv -> FACT_PRODUCT_RETURN
--
-- Option A: Oracle SQL Developer Import Wizard
--   Right-click each table -> Import Data -> Select CSV from data/clean/
--   Set Date Format to YYYY-MM-DD for DATE columns.
--
-- Option B: SQL*Loader Control File Example (fact_product_return.ctl):
--   LOAD DATA
--   INFILE 'data/clean/fact_product_return.csv'
--   INTO TABLE FACT_PRODUCT_RETURN
--   FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
--   TRAILING NULLCOLS
--   (
--     Return_ID, Order_ID, Product_ID, Customer_ID, Region_ID, Reason_ID,
--     Return_Date DATE "YYYY-MM-DD", Purchase_Date DATE "YYYY-MM-DD",
--     Product_Category, Product_Subcategory, Product_Price, Quantity,
--     Return_Reason, Return_Status, Refund_Status, Refund_Amount, Order_Value,
--     Sales_Channel, Region, Customer_Segment, Product_Condition, Supplier,
--     Days_To_Return, Days_To_Refund, Is_Expedited_Refund
--   )
-- ============================================================================

-- Post-Load Row Count Verification
SELECT 'DIM_REGION' AS Table_Name, COUNT(*) AS Row_Count FROM DIM_REGION
UNION ALL
SELECT 'DIM_DATE', COUNT(*) FROM DIM_DATE
UNION ALL
SELECT 'DIM_RETURN_REASON', COUNT(*) FROM DIM_RETURN_REASON
UNION ALL
SELECT 'DIM_PRODUCT', COUNT(*) FROM DIM_PRODUCT
UNION ALL
SELECT 'DIM_CUSTOMER', COUNT(*) FROM DIM_CUSTOMER
UNION ALL
SELECT 'DIM_ORDER', COUNT(*) FROM DIM_ORDER
UNION ALL
SELECT 'FACT_PRODUCT_RETURN', COUNT(*) FROM FACT_PRODUCT_RETURN;

-- Referential Integrity Verification (Expect 0 rows)
SELECT COUNT(*) AS Orphan_Orders
FROM FACT_PRODUCT_RETURN f
LEFT JOIN DIM_ORDER o ON f.Order_ID = o.Order_ID
WHERE o.Order_ID IS NULL;
