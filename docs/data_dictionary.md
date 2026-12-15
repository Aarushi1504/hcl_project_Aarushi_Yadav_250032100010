# Data Dictionary: ShopSphere Product Return and Refund Analysis

The complete machine-readable data dictionary is available in [data_dictionary.csv](file:///c:/Users/manisha/OneDrive%20-%20ABES/Desktop/hcl%20project/hcl_project_Aarushi_Yadav_250032100010/docs/data_dictionary.csv). Below is the summary across all seven relational tables.

## 1. `FACT_PRODUCT_RETURN` (`fact_product_return.csv`)
**Grain:** One row per product return request for a specific order item.

| Column | Type | Nullable | Key | Validation & Business Rules |
|---|---|---|---|---|
| `Return_ID` | VARCHAR2(20) | No | PK | Unique `RET-XXXXXX` |
| `Order_ID` | VARCHAR2(20) | No | FK | References `DIM_ORDER(Order_ID)` |
| `Product_ID` | VARCHAR2(20) | No | FK | References `DIM_PRODUCT(Product_ID)` |
| `Customer_ID` | VARCHAR2(20) | No | FK | References `DIM_CUSTOMER(Customer_ID)` |
| `Region_ID` | VARCHAR2(10) | No | FK | References `DIM_REGION(Region_ID)` |
| `Reason_ID` | VARCHAR2(10) | No | FK | References `DIM_RETURN_REASON(Reason_ID)` |
| `Return_Date` | DATE | No | - | ISO `YYYY-MM-DD`, `>= Purchase_Date` |
| `Purchase_Date` | DATE | No | - | ISO `YYYY-MM-DD`, matches `DIM_ORDER` |
| `Product_Category` | VARCHAR2(50) | No | - | 6 canonical categories |
| `Product_Subcategory` | VARCHAR2(60) | No | - | Valid subcategory |
| `Product_Price` | NUMBER(10,2) | No | - | `> 0` INR |
| `Quantity` | NUMBER(5) | No | - | `>= 1` and `<= DIM_ORDER.Total_Units` |
| `Return_Reason` | VARCHAR2(60) | No | - | 8 canonical return reasons |
| `Return_Status` | VARCHAR2(20) | No | - | `Requested`, `Pending`, `Approved`, `Rejected`, `Completed`, `Cancelled` |
| `Refund_Status` | VARCHAR2(20) | No | - | `Pending`, `Processing`, `Completed`, `Rejected`, `Not Applicable` |
| `Refund_Amount` | NUMBER(12,2) | No | - | `>= 0` and `<= Product_Price * Quantity` (0 for Rejected/Not Applicable) |
| `Order_Value` | NUMBER(12,2) | No | - | `> 0` INR |
| `Sales_Channel` | VARCHAR2(30) | No | - | `Mobile App`, `Web Portal`, `Marketplace Partner` |
| `Region` | VARCHAR2(20) | No | - | `North`, `South`, `East`, `West` |
| `Customer_Segment` | VARCHAR2(20) | No | - | `Regular`, `Premium`, `New`, `VIP` |
| `Product_Condition` | VARCHAR2(30) | No | - | `Unopened`, `Like New`, `Opened - Good`, `Damaged`, `Missing Parts`, `Not Inspected` |
| `Supplier` | VARCHAR2(60) | No | - | Valid supplier from `DIM_PRODUCT` |
| `Days_To_Return` | NUMBER(5) | No | - | `Return_Date - Purchase_Date >= 0` |
| `Days_To_Refund` | NUMBER(5) | Yes | - | `>= 0` when `Refund_Status = Completed`; legitimately `NULL` otherwise |
| `Is_Expedited_Refund` | VARCHAR2(5) | No | - | `Yes` or `No` |

## 2. Dimension Tables Summary
- **`DIM_PRODUCT` (`dim_product.csv`):** `Product_ID` (PK), `Product_Name`, `Product_Category`, `Product_Subcategory`, `Product_Price`, `Supplier`, `Warranty_Months`, `Is_Fragile`.
- **`DIM_CUSTOMER` (`dim_customer.csv`):** `Customer_ID` (PK), `Customer_Segment`, `Region_ID` (FK), `Region`, `Account_Tenure_Months`, `Preferred_Channel`.
- **`DIM_DATE` (`dim_date.csv`):** `Date_Key` (PK), `Full_Date`, `Year`, `Quarter`, `Month_Number`, `Month_Name`, `Year_Month`, `Day_Of_Week`, `Is_Weekend`, `Festival_Season`.
- **`DIM_REGION` (`dim_region.csv`):** `Region_ID` (PK), `Region`, `State`, `City_Tier`, `Logistics_Hub`.
- **`DIM_RETURN_REASON` (`dim_return_reason.csv`):** `Reason_ID` (PK), `Return_Reason`, `Reason_Category`, `Is_Controllable`.
- **`DIM_ORDER` (`dim_order.csv`):** `Order_ID` (PK), `Customer_ID` (FK), `Region_ID` (FK), `Region`, `Primary_Product_ID` (FK), `Purchase_Date`, `Date_Key` (FK), `Sales_Channel`, `Payment_Method`, `Total_Units`, `Order_Value`.
