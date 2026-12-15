# Data Quality Audit Summary

## Overview
- **Original Raw Fact Rows:** 17,620
- **Cleaned Fact Rows Retained:** 17,405
- **Excluded Rows:** 215 (120 duplicate `Return_ID`s, 60 orphan foreign keys, 35 invalid `Return_Status` values)
- **Referential Integrity:** 100% verified across all 7 tables (`0` orphan keys remaining)
- **Legitimate Preserved Nulls:** 8,123 rows have `Days_To_Refund = NULL` because `Refund_Status` is `Pending`, `Processing`, `Rejected`, or `Not Applicable`.

## Remediation Summary Table
| Step | Issue Detected | Records Affected | Action Taken |
|---|---|---:|---|
| 1 | Duplicate Return_ID records | 120 | Dropped exact duplicate Return_ID rows keeping first occurrence. |
| 2 | Orphan foreign keys (Order_ID, Product_ID, Customer_ID, Region_ID, Reason_ID) | 60 | Excluded orphan records that violate foreign-key constraints. |
| 3 | Inconsistent Product_Category casing/whitespace/spelling | 240 | Normalized whitespace/casing and mapped variants to 6 canonical categories. |
| 4 | Invalid Return_Status values | 35 | Excluded records with unrecognized Return_Status outside canonical domain. |
| 5 | Invalid Sales_Channel values | 35 | Backfilled Sales_Channel from authoritative DIM_ORDER table. |
| 6 | Missing Supplier, Customer_Segment, and Product_Condition | 368 | Backfilled Supplier/Customer_Segment from dimensions; labeled missing condition as 'Not Inspected'. |
| 7 | Non-ISO date formats in Return_Date | 199 | Parsed mixed DD/MM/YYYY and DD-Mon-YYYY strings and standardized to ISO YYYY-MM-DD. |
| 8 | Negative Days_To_Return / Days_To_Refund & extreme Days_To_Refund (>60) | 144 | Recomputed Days_To_Return from dates; replaced invalid/extreme completed Days_To_Refund with median (7 days); preserved legitimate NULLs for non-completed refunds. |
| 9 | Invalid numeric values & extreme Refund_Amount outliers | 195 | Restored Product_Price from DIM_PRODUCT, set Quantity>=1, and capped/recomputed Refund_Amount <= Product_Price * Quantity. |
| 10 | Inconsistent Is_Expedited_Refund boolean encodings | 299 | Standardized all variants (Y/N, 1/0, yes/no, TRUE/false) to 'Yes'/'No'. |
