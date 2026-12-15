# Product Return and Refund Analysis — ShopSphere

An end-to-end, industry-oriented Data Analytics project for **ShopSphere** (a fictional pan-India multi-category e-commerce retailer), covering problem definition, synthetic data generation with controlled data-quality anomalies, automated Python data cleaning, Oracle SQL star-schema warehousing, KPI & statistical analysis, Jupyter Notebook EDA, Power BI dashboard specifications, and an enterprise Streamlit web application.

---

## Problem Statement
ShopSphere is experiencing escalating reverse-logistics expenses and margin erosion due to rising product returns across its digital sales channels. Management currently lacks unified visibility into which product categories, suppliers, regions, and operational bottlenecks drive the highest return rates, refund exposure in INR, and refund processing delays. This project establishes an end-to-end data analytics pipeline—spanning data cleaning, Oracle SQL warehousing, Python statistical analysis, Power BI reporting, and a Streamlit executive application—to transform raw return transactions into actionable operational insights.

## Project Objectives
1. **Standardize & Clean Transactional Data:** Detect, log, and resolve 10 controlled data-quality issue types across 7 relational tables while preserving legitimate pending/rejected cases and 100% referential integrity.
2. **Oracle Star Schema Warehouse:** Architect an Oracle SQL star schema (`FACT_PRODUCT_RETURN` + 6 dimensions) with views and 14 analytical SQL queries.
3. **Quantify Business KPIs:** Compute 12 standardized KPIs in INR with zero-denominator guards and generate 10 publication-quality visualizations.
4. **Interactive BI Delivery:** Provide a 3-page Power BI design specification (with DAX measures) and an 8-page enterprise Streamlit web application.

## Technologies Used
- **Language:** Python 3.13 (`pandas`, `numpy`, `matplotlib`, `seaborn`, `plotly`, `scikit-learn`)
- **Database:** Oracle SQL (DDL, Views, CTEs, Window Functions: `RANK`, `ROW_NUMBER`, `LAG`, `MEDIAN`)
- **BI & Web App:** Microsoft Power BI (DAX), Streamlit, Plotly
- **Notebook & VCS:** Jupyter Notebook (`nbconvert`), Git & GitHub

## Dataset Description
Seven interconnected relational tables spanning 24 months (`2024-01-01` to `2025-12-31`):
- `fact_product_return.csv` (17,620 raw → 17,405 cleaned return records)
- `dim_order.csv` (62,000 orders, 90,590 sold units)
- `dim_product.csv` (240 SKUs across 6 categories & 12 suppliers)
- `dim_customer.csv` (12,000 customers across `Regular`, `Premium`, `New`, `VIP`)
- `dim_region.csv` (16 Indian states across `North`, `South`, `East`, `West`)
- `dim_date.csv` (731 calendar days with Indian festival sale tags)
- `dim_return_reason.csv` (8 standardized return reasons)

## Project Architecture
```text
hcl_project_Aarushi_Yadav_250032100010/
├── app/streamlit_app.py              # 8-page enterprise Streamlit dashboard
├── .streamlit/config.toml            # Corporate theme configuration
├── data/
│   ├── raw/                          # Generated raw CSVs with 10 injected issues
│   └── clean/                        # Validated, referentially intact CSVs
├── docs/                             # Topic design, Problem Statement, SRS, Data Dictionary, ER/Star Schema, Insights
├── notebooks/
│   └── Product_Return_and_Refund_Analysis_Analysis.ipynb
├── powerbi/                          # DAX measures, data model, 3-page layout guide
├── reports/
│   ├── charts/                       # 10 Matplotlib/Seaborn PNG charts
│   ├── kpis.json                     # Calculated KPIs & baseline model metrics
│   ├── injected_issues_manifest.csv  # Manifest of 10 injected anomaly types
│   ├── data_quality_log.csv          # Step-by-step cleaning audit log
│   └── data_quality_summary.md       # Human-readable audit report
├── scripts/
│   ├── generate_data.py              # Reproducible synthetic generator (seed=42)
│   ├── clean_data.py                 # Automated Pandas/NumPy cleaning pipeline
│   └── analyze_data.py               # KPI engine, 10 charts, baseline model
├── sql/
│   ├── oracle_schema.sql             # Oracle DDL with PK/FK/CHECK & indexes
│   ├── oracle_load.sql               # SQL*Loader & validation script
│   ├── oracle_views.sql              # Reusable analytical views
│   └── oracle_queries.sql            # 14 Oracle analytical queries
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation & Execution

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Data Pipeline
```bash
python scripts/generate_data.py
python scripts/clean_data.py
python scripts/analyze_data.py
```

### 3. Execute Jupyter Notebook
```bash
python -m nbconvert --to notebook --execute --inplace notebooks/Product_Return_and_Refund_Analysis_Analysis.ipynb
```

### 4. Oracle SQL Execution
1. Open Oracle SQL Developer or SQL*Plus connected to Oracle 19c/21c/XE.
2. Run `sql/oracle_schema.sql` to create all 7 tables, constraints, and indexes.
3. Import CSVs from `data/clean/` in parent-first order (`DIM_*` then `FACT_PRODUCT_RETURN`) as documented in `sql/oracle_load.sql`.
4. Run `sql/oracle_views.sql` and `sql/oracle_queries.sql`.

### 5. Run Streamlit Web App Locally
```bash
streamlit run app/streamlit_app.py
```

### 6. Deploy to Streamlit Community Cloud
1. Push this repository to GitHub.
2. Visit [share.streamlit.io](https://share.streamlit.io/), select your repository, branch `main`, and main file path `app/streamlit_app.py`.
3. Click **Deploy** (dependencies are automatically installed from `requirements.txt`).

### 7. Power BI Setup
Follow [powerbi/data_model.md](powerbi/data_model.md), import `data/clean/*.csv`, paste measures from [powerbi/measures.dax](powerbi/measures.dax), and build the 3 pages defined in [powerbi/dashboard_layout.md](powerbi/dashboard_layout.md).

## Key Findings (Simulated Synthetic Data)
- **Total Orders:** 62,000 | **Return Requests:** 17,405 | **Unit Return Rate:** 23.62%
- **Total Completed Refund Exposure:** INR 10,69,46,180 (**13.67%** of total sales)
- **Average Completed Refund:** INR 11,521.89 | **Avg Days to Refund:** 6.95 days
- **Highest Return Category:** Fashion (**39.34%** unit return rate) | **Lowest:** Beauty & Personal Care (**12.39%**)
- **Top Return Reason:** Product Not as Expected (**20.91%** of returns)

## Screenshots
Generated static charts are stored in `reports/charts/` (10 PNG files). Interactive views are available in `app/streamlit_app.py`.

## Limitations & Future Improvements
- **Limitations:** Synthetic dataset (`seed=42`) models simulated e-commerce dynamics; `DIM_ORDER` tracks one primary SKU per order.
- **Future Improvements:** Multi-item basket modeling, live Oracle DB connector in Streamlit, and automated anomaly alerting.
