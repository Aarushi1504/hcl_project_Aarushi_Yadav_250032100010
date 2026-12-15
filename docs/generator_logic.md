# Synthetic Data Generator Logic (`scripts/generate_data.py`)

## Overview
All datasets in `data/raw/` are generated deterministically using NumPy's `default_rng(42)` (`SEED = 42`) to ensure full reproducibility across runs and environments.

## Generation Architecture
1. **Dimension Tables:**
   - `dim_region.csv`: 16 Indian state/tier combinations across 4 zones (`North`, `South`, `West`, `East`) mapped to 6 regional logistics hubs.
   - `dim_date.csv`: 731 daily calendar records from `2024-01-01` to `2025-12-31`, including `Festival_Season` flags (`Diwali Sale`, `Republic Day Sale`, `Independence Sale`, `End of Season Sale`).
   - `dim_return_reason.csv`: 8 standardized return reasons grouped into 5 operational categories (`Quality`, `Logistics`, `Sizing & Fit`, `Expectation`, `Buyer Remorse`).
   - `dim_product.csv`: 240 SKUs across 6 categories and 20 subcategories with realistic INR pricing, warranty periods, fragility flags, and 12 suppliers.
   - `dim_customer.csv`: 12,000 customers distributed across `Regular` (48%), `Premium` (22%), `New` (20%), and `VIP` (10%) segments.
   - `dim_order.csv`: 62,000 orders with seasonal month weights peaking in October–November (Diwali festive surge).

2. **Fact Table (`fact_product_return.csv`):**
   - Return propensity is modeled as a function of `Product_Category` (Fashion highest at ~36%, Beauty lowest at ~12%), `Supplier` risk multipliers (`Zenith Tech Supply` and `UrbanTrend India` elevated), `Sales_Channel` (`Marketplace Partner` +18%), `Region`, and festive months.
   - Return reasons, product conditions, `Return_Status`, `Refund_Status`, `Days_To_Return`, and `Days_To_Refund` follow realistic conditional probability distributions.
   - Legitimate `NaN` values are preserved in `Days_To_Refund` whenever `Refund_Status` is not `Completed`.

3. **Controlled Data-Quality Injection:**
   Ten distinct anomaly types are injected into `fact_product_return.csv` and cataloged in `reports/injected_issues_manifest.csv`:
   1. Duplicate `Return_ID` rows (120 rows)
   2. Missing values in `Product_Condition`, `Supplier`, `Customer_Segment`, and `Refund_Amount`
   3. Inconsistent `Product_Category` casing/whitespace/spelling (240 rows)
   4. Invalid `Return_Status` and `Sales_Channel` values (70 rows)
   5. Mixed `Return_Date` formats (`DD/MM/YYYY`, `DD-Mon-YYYY`) (200 rows)
   6. Negative `Days_To_Return` and `Days_To_Refund` (110 rows)
   7. Negative `Product_Price`/`Refund_Amount` and zero `Quantity` (75 rows)
   8. Orphan `Product_ID`, `Customer_ID`, and `Order_ID` foreign keys (60 rows)
   9. Inconsistent `Is_Expedited_Refund` flag encodings (`Y`, `N`, `1`, `0`, `yes`, `no`, `TRUE`, `false`) (300 rows)
   10. Extreme outliers in `Refund_Amount` (15x `Order_Value`) and `Days_To_Refund` (365/999 days) (75 rows)
