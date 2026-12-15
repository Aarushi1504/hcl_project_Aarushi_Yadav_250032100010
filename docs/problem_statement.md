# Problem Statement: Product Return and Refund Analysis

## Problem Statement
ShopSphere, a multi-category Indian e-commerce retailer, is experiencing escalating reverse-logistics expenses and margin erosion due to rising product returns across its digital sales channels. Management currently lacks unified visibility into which product categories, suppliers, regions, and operational bottlenecks drive the highest return rates, refund exposure in INR, and refund processing delays. This project establishes an end-to-end data analytics pipeline—spanning data cleaning, Oracle SQL warehousing, Python statistical analysis, Power BI reporting, and a Streamlit executive application—to transform raw return transactions into actionable operational insights.

## Measurable Project Objectives
1. **Standardize and Clean Transactional Data:** Build an automated Python cleaning pipeline that detects, logs, and resolves at least 8 categories of data-quality anomalies across 7 relational tables while achieving 100% referential integrity and preserving legitimate pending/rejected cases.
2. **Architect an Oracle Star Schema Warehouse:** Design and document an Oracle SQL-compatible star schema (`FACT_PRODUCT_RETURN` and 6 dimension tables) with at least 12 analytical SQL queries and reusable views to measure return rates, refund exposure, and supplier performance.
3. **Quantify Business KPIs and Operational Drivers:** Compute 12 standardized KPIs (including Return Rate, Refund Completion Rate, Return Approval Rate, and Average Days to Refund) and produce at least 8 publication-quality visualizations in Python and Jupyter Notebook.
4. **Deliver Interactive BI Dashboards:** Implement a 3-page Power BI design specification and an 8-page interactive Streamlit web application with dynamic filtering, Indian Rupee (INR) formatting, and exportable analytical tables.

## Key Business Questions
1. **Category Volume:** Which product categories and subcategories generate the highest absolute return volume and refund exposure (INR)?
2. **Overall Return Rate:** What is ShopSphere's overall product return rate, and how does it vary across product categories?
3. **Return Drivers:** Which return reasons contribute most to product returns, and how do they differ by category and product condition?
4. **Temporal Trends:** How do product returns, return rates, and refund amounts change month-over-month over the 24-month period?
5. **High-Risk Segments:** Which regions, suppliers, products, and customer segments exhibit the highest return rates and financial exposure?
6. **Operational Bottlenecks:** Which operational factors (sales channel, region, product condition, or return reason) are associated with delayed refunds (`Days_To_Refund`)?

## Project Scope
- **In Scope:** 24 months of synthetic order and return transactions (Jan 2024 – Dec 2025), 7 relational CSV tables, Python data generation and cleaning scripts, Oracle SQL DDL/DML/queries/views, Jupyter Notebook EDA, Power BI DAX measures and layout guide, and a full-featured Streamlit web application.
- **Out of Scope:** Live production ERP/payment-gateway integration, real-time streaming ingestion, and deployment on an external cloud Oracle instance (Oracle SQL scripts are validated for syntax and compatibility and documented for execution).

## Assumptions and Limitations
- **Synthetic Data:** All records are generated programmatically with a fixed random seed (`42`) to model realistic e-commerce dynamics; results demonstrate simulated relationships rather than real-world company performance.
- **Return Grain:** Each return record corresponds to one order line item; partial quantity returns within a line item are bounded by the original purchased quantity.
- **Currency:** All monetary values (`Product_Price`, `Order_Value`, `Refund_Amount`) are denominated in Indian Rupees (INR).
- **Tooling Availability:** Where local Oracle Database or Power BI Desktop executables are not present, complete Oracle-compatible SQL scripts, Power BI-ready clean CSVs, DAX measures, and build instructions are provided.

## Measurable Business KPIs
- **Total Orders** & **Total Products Sold**
- **Total Return Requests**
- **Return Rate (%)** = `(Returned Units / Sold Units) × 100`
- **Total Refund Amount (INR)** & **Average Refund Amount (INR)**
- **Refund Completion Rate (%)** = `(Completed Refund Requests / Approved Refund Requests) × 100`
- **Return Approval Rate (%)** = `(Approved Return Requests / Decided Return Requests) × 100`
- **Average Days to Refund**
- **Return Value Percentage (%)** = `(Total Refund Amount / Total Sales Value) × 100`
- **Monthly Return Growth (%)** & **Category-wise Return Rate (%)**
