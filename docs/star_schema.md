# Star Schema Architecture & draw.io Recreation Guide

## 1. Star Schema Design
The ShopSphere data warehouse follows a **Star Schema** centered on `FACT_PRODUCT_RETURN`, surrounded by six conformed dimension tables:
- **Fact Table:** `FACT_PRODUCT_RETURN`
  - **Grain:** One row per product return request for a specific order item (`Return_ID`).
  - **Measures:** `Quantity`, `Product_Price`, `Refund_Amount`, `Order_Value`, `Days_To_Return`, `Days_To_Refund`.
  - **Outcomes:** `Return_Status`, `Refund_Status`.
- **Dimensions:**
  1. `DIM_PRODUCT` (Product hierarchy, supplier, warranty, fragility)
  2. `DIM_CUSTOMER` (Segment, tenure, preferred channel)
  3. `DIM_DATE` (Calendar attributes & Indian festival sale seasons)
  4. `DIM_REGION` (Zone, state, city tier, logistics hub)
  5. `DIM_RETURN_REASON` (Standardized reason, category, controllability)
  6. `DIM_ORDER` (Order-level denominator for `Total_Units` and `Order_Value`)

The Mermaid ER diagram is stored in [er_diagram.mmd](file:///c:/Users/manisha/OneDrive%20-%20ABES/Desktop/hcl%20project/hcl_project_Aarushi_Yadav_250032100010/docs/er_diagram.mmd).

## 2. Recreating the ER Diagram in draw.io (diagrams.net)
1. Open [app.diagrams.net](https://app.diagrams.net/) and create a new blank diagram.
2. Click **Arrange → Insert → Advanced → Mermaid...**.
3. Copy the contents of `docs/er_diagram.mmd` and paste them into the Mermaid dialog, then click **Insert**.
4. Alternatively, use the **Entity Relation** shape library on the left sidebar:
   - Place `FACT_PRODUCT_RETURN` at the center (`#2563EB` header).
   - Arrange the 6 dimension tables radially around it (`#172B4D` headers).
   - Connect each dimension's PK to the corresponding FK in `FACT_PRODUCT_RETURN` using Crow's Foot notation (`1` to `0..N`).
5. Export as `PNG` or `SVG` for academic reports and presentations.
