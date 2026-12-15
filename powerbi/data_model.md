# Power BI Data Model Guide (`powerbi/data_model.md`)

## 1. Source Tables
Import all seven cleaned CSV files from `data/clean/` into Power BI Desktop:
1. `fact_product_return.csv`
2. `dim_order.csv`
3. `dim_product.csv`
4. `dim_customer.csv`
5. `dim_date.csv`
6. `dim_region.csv`
7. `dim_return_reason.csv`

## 2. Star Schema Relationships
Configure the following **One-to-Many (`1:*`)** single-direction relationships (Dimension → Fact):
- `dim_product[Product_ID]` → `fact_product_return[Product_ID]` (Active)
- `dim_product[Product_ID]` → `dim_order[Primary_Product_ID]` (Active — enables Return Rate % by Category)
- `dim_customer[Customer_ID]` → `fact_product_return[Customer_ID]` (Active)
- `dim_region[Region_ID]` → `fact_product_return[Region_ID]` (Active)
- `dim_return_reason[Reason_ID]` → `fact_product_return[Reason_ID]` (Active)
- `dim_order[Order_ID]` → `fact_product_return[Order_ID]` (Active)
- `dim_date[Full_Date]` → `fact_product_return[Return_Date]` (Active — primary reporting date)
- `dim_date[Full_Date]` → `dim_order[Purchase_Date]` (Inactive; activate via `USERELATIONSHIP` if slicing orders by purchase date)

## 3. Date Table & Formatting
- Mark `dim_date` as the official **Date Table** using `dim_date[Full_Date]`.
- Sort `dim_date[Month_Name]` by `dim_date[Month_Number]`.
- Format `Total Refund Amount`, `Average Refund Amount`, and `Order_Value` as `₹ #,##0.00` (INR).

## 4. Step-by-Step Build & Save Instructions
1. Open **Power BI Desktop** → **Get Data → Text/CSV** and load all 7 files from `data/clean/`.
2. Open **Model View** and verify the relationships listed above.
3. Create a dedicated `_Measures` table (Enter Data → blank table) and paste each measure from `powerbi/measures.dax`.
4. Build the 3 pages following `powerbi/dashboard_layout.md` using the ShopSphere color theme (`#172B4D`, `#2563EB`, `#0F766E`, `#F5F7FA`).
5. Save as `powerbi/ShopSphere_Returns_Dashboard.pbix`.
