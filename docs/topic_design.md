# Topic Intake and Domain Design: Product Return and Refund Analysis

## 1. Fictional Organization and Business Context
**ShopSphere** is a fictional pan-India multi-category e-commerce retailer operating across six product verticals: Electronics, Fashion, Home Appliances, Beauty & Personal Care, Accessories, and Home & Living. ShopSphere sells through three primary digital channels—Mobile App, Web Portal, and Marketplace Partner—serving Metro, Tier-1, Tier-2, and Tier-3 cities across four Indian geographical zones (North, South, East, and West).

With rapid order volume growth, ShopSphere has experienced rising reverse-logistics costs, inventory write-offs on damaged returns, and customer dissatisfaction caused by delayed refunds. Management requires an end-to-end, reproducible analytics platform to identify high-return categories, quantify financial refund exposure in Indian Rupees (INR), pinpoint underperforming suppliers, and streamline return approval and refund disbursement workflows.

## 2. Main Entity and Fact Grain
- **Main Entity:** Product Return
- **Fact Table:** `FACT_PRODUCT_RETURN`
- **Fact Grain:** One row represents **one product return request for a specific order line item** (uniquely identified by `Return_ID` and linked to `Order_ID` and `Product_ID`).
- **Time Horizon:** 24+ months (January 1, 2024 to December 31, 2025), enabling year-over-year and seasonal trend analysis.

## 3. Primary and Secondary Outcomes
- **Primary Outcome:** `Return_Status` — tracks the lifecycle of a return request (`Requested`, `Pending`, `Approved`, `Rejected`, `Completed`, `Cancelled`).
- **Secondary Outcome:** `Refund_Status` — tracks financial settlement (`Pending`, `Processing`, `Completed`, `Rejected`, `Not Applicable`).
- **Key Financial Measure:** `Refund_Amount` (INR) — actual or requested monetary refund associated with the returned item(s).

## 4. Seven Interconnected Relational Tables
1. `FACT_PRODUCT_RETURN`: Central fact table containing return transactions, statuses, quantities, financial amounts (`Refund_Amount`, `Order_Value`), condition, and turnaround durations (`Days_To_Return`, `Days_To_Refund`).
2. `DIM_PRODUCT`: Product catalog with `Product_ID`, `Product_Name`, `Product_Category`, `Product_Subcategory`, `Product_Price`, `Supplier`, and `Warranty_Months`.
3. `DIM_CUSTOMER`: Customer master with `Customer_ID`, `Customer_Segment` (`Regular`, `Premium`, `New`, `VIP`), `Account_Tenure_Months`, and `Region`.
4. `DIM_DATE`: Calendar dimension covering all purchase and return dates (`Date_Key`, `Full_Date`, `Year`, `Quarter`, `Month_Number`, `Month_Name`, `Day_Of_Week`, `Is_Weekend`, `Festival_Season`).
5. `DIM_REGION`: Geographic hierarchy (`Region_ID`, `Region`, `State`, `City_Tier`, `Logistics_Hub`).
6. `DIM_RETURN_REASON`: Standardized return reason taxonomy (`Reason_ID`, `Return_Reason`, `Reason_Category`, `Is_Controllable`).
7. `DIM_ORDER`: Order-level context (`Order_ID`, `Customer_ID`, `Purchase_Date`, `Order_Value`, `Total_Units`, `Sales_Channel`, `Payment_Method`).

## 5. Analytical Dimensions
- **Time:** Daily, monthly, quarterly, and festival-seasonality views across purchase and return dates.
- **Product:** Category, subcategory, unit price tier, and product-level return propensity.
- **Customer:** Segment (`New`, `Regular`, `Premium`, `VIP`) and order tenure.
- **Geography:** Indian zones (`North`, `South`, `East`, `West`) and city tiers (`Metro`, `Tier-1`, `Tier-2`, `Tier-3`).
- **Channel:** `Mobile App`, `Web Portal`, and `Marketplace Partner`.
- **Supplier:** Vendor/manufacturer attribution for quality-control benchmarking.
- **Return Reason:** Eight standardized reasons categorized into logistics, product quality, sizing/expectation, and buyer remorse.

## 6. Realistic Drivers Influencing Returns and Refunds
1. **Product Category & Fit Uncertainty:** Fashion (especially Footwear and Apparel) exhibits higher return rates driven by `Size or Fit Issue` and `Product Not as Expected`.
2. **Logistics & Packaging Quality:** Fragile items in Electronics and Home Appliances shipped to Tier-2/Tier-3 regions show elevated `Damaged During Delivery` and `Late Delivery` rates.
3. **Supplier Quality Variance:** Specific suppliers have higher defect rates (`Defective Product`, `Missing Components`), concentrating returns among a subset of SKUs.
4. **Sales Channel Dynamics:** `Marketplace Partner` orders experience slightly higher return rates and longer refund turnaround than direct `Mobile App` orders due to third-party reconciliation.
5. **Festival & Sale Seasonality:** Festive spikes (October–November Diwali season and July/January clearance sales) increase order volume and impulse-driven `Changed Mind` returns.
6. **Product Condition & Inspection Outcomes:** `Unopened` or `Like New` items are approved and refunded rapidly; `Damaged` or `Missing Parts` items face higher rejection or inspection delays (`Days_To_Refund`).
7. **Customer Segment Behavior:** `VIP` and `Premium` customers receive faster refund approvals, whereas `New` customers have higher return-to-order ratios on first-time apparel purchases.

## 7. Seasonality, Random Noise, and Business Relationships
- **Seasonality:** Monthly multipliers peak in October–November (festive shopping) and dip slightly in February–March and August.
- **Random Noise:** Gaussian and uniform jitter applied to prices, delivery/return lag days, and refund processing times to avoid deterministic artifacts.
- **Business Logic:** `Return_Status = Rejected` maps strictly to `Refund_Status = Rejected` or `Not Applicable` with `Refund_Amount = 0`; `Cancelled` maps to `Not Applicable`; `Pending`/`Requested` returns map to `Pending` refunds without completed refund dates.

## 8. Key Performance Indicators (KPIs)
| # | KPI Name | Formula | Numerator | Denominator | Period |
|---|---|---|---|---|---|
| 1 | **Total Orders** | `COUNT(DISTINCT Order_ID)` | Unique orders placed | N/A | Monthly / Overall |
| 2 | **Total Products Sold** | `SUM(Total_Units)` | Units sold across orders | N/A | Monthly / Overall |
| 3 | **Total Return Requests** | `COUNT(Return_ID)` | Return request records | N/A | Monthly / Overall |
| 4 | **Return Rate (%)** | `(Returned Units / Sold Units) * 100` | `SUM(Quantity)` returned | `SUM(Total_Units)` sold | Monthly / Category |
| 5 | **Total Refund Amount (INR)** | `SUM(Refund_Amount)` (Completed) | Completed refund INR | N/A | Monthly / Overall |
| 6 | **Average Refund Amount (INR)** | `Total Completed Refund / Completed Refunds` | Completed refund INR | Count of completed refunds | Monthly / Segment |
| 7 | **Refund Completion Rate (%)** | `(Completed Refunds / Approved Refunds) * 100` | `Refund_Status = Completed` | Approved return requests | Monthly / Channel |
| 8 | **Return Approval Rate (%)** | `(Approved + Completed Returns / Decided Returns) * 100` | Approved/Completed returns | Decided (`Approved`, `Completed`, `Rejected`) | Monthly / Category |
| 9 | **Average Days to Refund** | `AVG(Days_To_Refund)` | Sum of refund turnaround days | Completed refund count | Monthly / Channel |
| 10 | **Return Value Percentage (%)** | `(Total Refund Amount / Total Sales Value) * 100` | Completed refund INR | `SUM(Order_Value)` | Monthly / Overall |
| 11 | **Monthly Return Growth (%)** | `((Current - Previous) / Previous) * 100` | MoM change in returns | Previous month returns | Month-over-Month |

## 9. Topic-Specific Analytical Techniques
- **Pareto / Concentration Analysis:** Identifying the top 20% of products and suppliers driving the majority of return volume and refund exposure.
- **Turnaround & Bottleneck Analysis:** Distribution of `Days_To_Return` and `Days_To_Refund` across channels, regions, and product conditions.
- **Cohort / Segment & Cross-Tabulation:** Comparing return rates across `Region × Category` and `Channel × Return_Reason`.
- **Exploratory Return-Risk Classification (Optional Baseline):** Logistic Regression / Random Forest with class-imbalance weighting (`class_weight='balanced'`) to inspect feature associations with return rejection/approval or high refund risk (explicitly framed as synthetic pattern exploration, not real-world prediction).

## 10. Synthetic vs. Public Data Decision
Three public datasets were evaluated against ShopSphere's schema and KPI requirements:

| Dataset | Source & Link | License | Approximate Records | Key Columns Available | Assessment & Gaps |
|---|---|---|---|---|---|
| **Brazilian E-Commerce Public Dataset by Olist** | Kaggle (`olistbr/brazilian-ecommerce`) | CC BY-NC-SA 4.0 | ~100,000 orders (2016–2018) | `order_id`, `order_status`, `price`, `freight_value`, `product_category_name`, `customer_state`, `review_score` | Lacks explicit `Return_Reason`, `Return_Status`, `Refund_Status`, `Refund_Amount`, `Product_Condition`, and `Days_To_Refund`. |
| **UCI Online Retail II** | UCI ML Repository (`archive.ics.uci.edu/dataset/502/online+retail+ii`) | CC BY 4.0 / Academic attribution | ~1,067,371 rows (2009–2011) | `InvoiceNo` (`C` prefix for cancellations), `StockCode`, `Description`, `Quantity`, `InvoiceDate`, `Price`, `Customer ID`, `Country` | Captures cancellations via negative quantities, but lacks return reasons, refund processing durations, supplier names, and product conditions. |
| **Synthetic E-Commerce Returns Management Dataset** | Kaggle (`kaggle.com`) | Apache 2.0 | Unverified exact row count without download | `Return_Status`, `Return_Reason`, `Days_to_Return`, product categories, shipping methods | Single flat table; does not provide the 7-table star schema, Indian geography/INR context, or controlled data-quality injection required for this project. |

**Decision:** Use a **reproducible synthetic dataset** (`seed=42`) tailored to ShopSphere's 7-table relational schema, Indian Rupee (INR) currency, and 24-month operational horizon, with controlled data-quality anomalies injected and logged for end-to-end engineering demonstration.

## 11. Ethics and Privacy Considerations
- All customer IDs, names, orders, suppliers, and financial amounts are 100% synthetic; no real Personally Identifiable Information (PII) is used or stored.
- Analytical insights and any baseline classification outputs are strictly for aggregate operational improvement and must never be used for automated punitive actions against individual customers.
- All findings are explicitly labeled as simulated relationships derived from synthetic data.
