# Business Insights & Recommendations: ShopSphere

> **Disclaimer:** The dataset used in this project is 100% synthetic (`seed=42`). All findings below demonstrate simulated business relationships for ShopSphere and do not represent real-world company performance.

---

## 1. Calculated Key Findings
1. **Overall Return & Refund Scale:** Across **62,000** orders (**90,590** units sold, **INR 78,25,38,620** total sales), ShopSphere recorded **17,405** valid return requests (**21,394** returned units), yielding an overall unit return rate of **23.62%** and completed refund exposure of **INR 10,69,46,180** (**13.67%** of gross sales value).
2. **Category Return Disparity:** **Fashion** generates both the highest return volume and highest unit return rate at **39.34%**, followed by **Electronics (25.73%)** and **Home Appliances (22.18%)**. In contrast, **Beauty & Personal Care** records the lowest return rate at **12.39%**.
3. **Top Return Drivers:** **Product Not as Expected** is the single largest return reason (**20.91%** of all return requests), alongside controllable quality and logistics issues (`Defective Product`, `Damaged During Delivery`, `Size or Fit Issue`).
4. **Refund Turnaround & Completion:** ShopSphere achieves a **87.36%** return approval rate and **76.22%** refund completion rate, with an average completed refund amount of **INR 11,521.89** and average refund turnaround of **6.95 days** (and **9.83 days** average from purchase to return request).
5. **Regional & Seasonal Concentration:** The **East** zone accounts for the highest return volume, and return requests surge during the October–November festive season, with the latest month showing **+18.17%** month-over-month return growth.
6. **Exploratory Return-Risk Associations:** A balanced baseline Logistic Regression model on decided returns (`precision = 0.191`, `recall = 0.455`) indicates that `Product_Condition = Damaged` and `Return_Reason = Size or Fit Issue` are positively associated with return rejections in the simulated data.

---

## 2. Practical Business Recommendations
1. **Enhance Fashion Sizing & Product Expectation Clarity:** Deploy interactive size-fit calculators, garment measurement tables, and verified buyer fit reviews on Fashion PDPs to curb `Size or Fit Issue` and `Product Not as Expected` returns.
2. **Enforce Supplier Quality Gatekeeping:** Implement mandatory pre-dispatch QC audits and defect-rate SLA penalties for high-defect suppliers (`Zenith Tech Supply`, `UrbanTrend India`).
3. **Upgrade Fragile-Item Packaging:** Require shock-absorbent, double-walled packaging for fragile Electronics and Home Appliances routed to Tier-2 and Tier-3 hubs to reduce `Damaged During Delivery` claims.
4. **Automate Low-Risk Refund Approvals:** Introduce instant automated refund approval for `Unopened` or `Like New` returns from `VIP` and `Premium` customers to bring average refund turnaround below 5 days.
5. **Streamline Marketplace Partner Reconciliation:** Integrate automated webhook-based return verification with `Marketplace Partner` channels to eliminate multi-day settlement delays.

---

## 3. Operational Improvements
1. **Dynamic Return-Reason Monitoring:** Track weekly shifts in `Is_Controllable = Yes` return reasons across categories and trigger automated alerts when any SKU exceeds a 30% return rate.
2. **Pre-Shipment Order Verification:** Add barcode-scan verification at regional fulfillment hubs (`DEL-HUB`, `BLR-HUB`, `BOM-HUB`, `CCU-HUB`) to eliminate `Wrong Product Delivered` and `Missing Components`.
3. **Proactive Customer Support:** Offer instant size-exchange incentives or partial store-credit vouchers before finalizing `Changed Mind` cancellations.

---

## 4. Limitations
1. **Synthetic Data Simulation:** All transactions, prices, and customer behaviors are generated programmatically (`seed=42`) and cannot be generalized as empirical retail benchmarks.
2. **Order-Line Grain Simplification:** `DIM_ORDER` models one primary product SKU per order, whereas real-world e-commerce orders frequently contain multi-SKU baskets.
3. **Offline Database & BI Tooling:** Oracle SQL scripts and Power BI DAX measures are validated for syntax and schema alignment, while live execution depends on local Oracle XE / Power BI Desktop availability.
