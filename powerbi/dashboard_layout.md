# Power BI 3-Page Dashboard Layout Specification

## Visual Identity & Theme
- **Canvas Background:** `#F5F7FA` | **Card Background:** `#FFFFFF` | **Border:** `#E2E8F0`
- **Primary Text / Headers:** `#172B4D` | **Secondary Text:** `#64748B`
- **Accents:** `#2563EB` (Primary), `#0F766E` (Positive/Teal), `#D97706` (Pending/Amber), `#DC2626` (Exposure/Red)
- **Typography:** Segoe UI / Inter, clean corporate hierarchy, zero emojis.

## Global Slicer Panel (Left / Top Filter Bar on All Pages)
- `dim_date[Full_Date]` (Between Date Range)
- `dim_product[Product_Category]` & `dim_product[Product_Subcategory]`
- `dim_region[Region]`
- `dim_order[Sales_Channel]`
- `dim_customer[Customer_Segment]`
- `fact_product_return[Return_Status]` & `fact_product_return[Refund_Status]`

---

## Page 1: Executive Overview
- **Top KPI Row (4 Cards):** `Total Orders`, `Total Return Requests`, `Return Rate %`, `Total Refund Amount`.
- **Middle Row:**
  - Left (60%): Line & Clustered Column Chart — `Monthly Return Trend` (`Year_Month` vs `Total Return Requests` & `Total Refund Amount`).
  - Right (40%): Horizontal Bar Chart — `Category-wise Returns` (`Product_Category` vs `Total Return Requests`).
- **Bottom Row:**
  - Left (50%): Donut / Bar Chart — `Return Reason Distribution`.
  - Right (50%): Clustered Bar / Map — `Regional Refund Exposure` (`Region` vs `Total Refund Amount`).

## Page 2: Return and Refund Performance
- **Top Row:**
  - Left: `Return Rate % by Category` (Bar Chart, conditional color > 30% in `#DC2626`).
  - Right: `Return Rate % by Subcategory` (Top/Bottom ranked bar chart).
- **Middle Row:**
  - Left: `Refund Amount by Category` (`#0F766E`).
  - Right: `Refund Processing Time` (Histogram / Column chart of `Days_To_Refund` + `Average Days to Refund` card).
- **Bottom Row:**
  - Left (35%): `Refund Status Distribution` (Stacked Bar).
  - Center (35%): `Supplier Performance` (Table: `Supplier`, `Total Return Requests`, `Refund Exposure`, `Average Days to Refund`).
  - Right (30%): `Top and Bottom Products` (Ranked SKU table).

## Page 3: Customer and Regional Insights
- **Top Row:**
  - Left: `Customer Segment Analysis` (`Customer_Segment` vs `Total Return Requests` & `Average Refund Amount`).
  - Right: `Regional Performance` (`Region` & `City_Tier` matrix).
- **Middle Row:**
  - Left: `Sales Channel Comparison` (`Sales_Channel` vs `Total Return Requests` & `Average Days to Refund`).
  - Right: `Product Return Distribution` (Treemap / Bar by `Product_Condition`).
- **Bottom Row:**
  - Full-width Table: `Detailed Return Records` (`Return_ID`, `Return_Date`, `Product_Category`, `Return_Reason`, `Return_Status`, `Refund_Status`, `Refund_Amount`, `Region`, `Sales_Channel`).
