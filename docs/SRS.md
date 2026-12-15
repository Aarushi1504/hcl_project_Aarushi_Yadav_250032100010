# Software Requirements Specification (SRS)
## Project: Product Return and Refund Analysis (ShopSphere)

---

## 1. Introduction
### 1.1 Purpose
This Software Requirements Specification (SRS) defines the functional, non-functional, data, and architectural requirements for the **Product Return and Refund Analysis** platform built for **ShopSphere**. It serves as a technical blueprint for data engineering, database design, analytical modeling, and BI dashboard delivery.

### 1.2 Scope
The system ingests raw multi-table e-commerce order and return records, performs automated data-quality remediation, stores normalized star-schema tables in Oracle SQL, computes business KPIs in Python and DAX, and presents interactive analytics via Jupyter Notebook, Power BI, and a Streamlit web application.

### 1.3 Objectives
- Provide a reproducible, modular Python data pipeline (`generate_data.py`, `clean_data.py`, `analyze_data.py`).
- Enforce referential integrity across 7 relational tables.
- Deliver executive-grade, minimalist UI/UX dashboards with dynamic multi-dimensional filtering.

## 2. Intended Audience and User Roles
| Role | Description | Primary Needs |
|---|---|---|
| **Data Analyst** | Builds and maintains ETL scripts, SQL queries, and notebooks | Reproducible scripts, data-quality logs, clear data dictionary, modular code |
| **Business Decision-Maker** | Operations, Category, and Finance managers at ShopSphere | High-level KPIs, INR refund exposure, supplier/category rankings, bottleneck insights |
| **Academic / Technical Evaluator** | Faculty reviewers, internship interviewers, and portfolio assessors | End-to-end rigor, accurate formulas, clean architecture, documentation completeness |

## 3. System Environment
- **Operating System:** Windows 10/11 (cross-platform relative paths supported)
- **Programming Language:** Python 3.10+ (`pandas`, `numpy`, `matplotlib`, `seaborn`, `plotly`, `streamlit`, `scikit-learn`, `jupyter`)
- **Database:** Oracle Database 19c / 21c / XE (Oracle SQL & SQL*Plus / SQL Developer)
- **BI & Visualization:** Microsoft Power BI Desktop, Plotly, Matplotlib/Seaborn
- **Version Control:** Git and GitHub

## 4. Assumptions and Dependencies
- Relative paths are resolved from the repository root.
- Raw data is generated locally via `scripts/generate_data.py` with `seed=42`.
- All downstream consumers (SQL loader, `analyze_data.py`, Jupyter Notebook, Power BI, Streamlit) read exclusively from `data/clean/`.

## 5. Functional Requirements
| ID | Requirement Description | Priority |
|---|---|---|
| **FR-01** | **Data Generation:** Generate 7 interconnected CSV tables in `data/raw/` with 15,000–20,000 return fact rows spanning 24 months and inject >=8 controlled data-quality issue types. | High |
| **FR-02** | **Data Cleaning:** Read all raw CSVs, deduplicate, standardize text/categories, parse dates, fix/flag invalid numbers/durations, enforce foreign-key integrity, and output clean CSVs to `data/clean/`. | High |
| **FR-03** | **Audit Logging:** Produce `reports/injected_issues_manifest.csv`, `reports/data_quality_log.csv`, and `reports/data_quality_summary.md` documenting row counts and all remediation actions. | High |
| **FR-04** | **Oracle Database Schema:** Define Oracle DDL (`oracle_schema.sql`) with PKs, FKs, CHECK constraints, indexes, and load/view/query scripts (`oracle_load.sql`, `oracle_views.sql`, `oracle_queries.sql`). | High |
| **FR-05** | **KPI Computation:** Compute at least 12 KPIs with zero-denominator guards and export `reports/kpis.json`. | High |
| **FR-06** | **Static Visualizations:** Generate at least 8 formatted Matplotlib/Seaborn charts in `reports/charts/`. | High |
| **FR-07** | **Jupyter Notebook:** Provide an end-to-end executable notebook (`notebooks/Product_Return_and_Refund_Analysis_Analysis.ipynb`) with beginner-friendly Markdown explanations. | High |
| **FR-08** | **Interactive Streamlit App:** Build an 8-page Streamlit app (`app/streamlit_app.py`) with sidebar navigation, multi-select/date filters, reset button, dynamic KPI cards, Plotly charts, dynamic insights, and CSV export. | High |
| **FR-09** | **Power BI Assets:** Provide DAX measures (`powerbi/measures.dax`), data model guide (`powerbi/data_model.md`), and 3-page layout spec (`powerbi/dashboard_layout.md`). | Medium |
| **FR-10** | **Empty-State Handling:** Display clear, graceful empty-state messages in Streamlit when filter combinations yield zero rows. | Medium |

## 6. Non-Functional Requirements
| ID | Category | Requirement | Measurement Method | Expected Standard |
|---|---|---|---|---|
| **NFR-01** | **Reproducibility** | Fixed random seed and deterministic pipeline | Re-running `generate_data.py` & `clean_data.py` | Identical row counts and KPIs across runs |
| **NFR-02** | **Performance** | Fast dashboard loading and filtering | Streamlit `@st.cache_data` load & filter response | < 2 seconds per filter interaction |
| **NFR-03** | **Reliability** | Safe handling of missing values and zero denominators | Unit/pipeline validation checks | Zero unhandled exceptions or `ZeroDivisionError` |
| **NFR-04** | **Maintainability** | Modular functions, consistent column names, clear comments | Code review across Python/SQL/DAX | Consistent schema names across all layers |
| **NFR-05** | **Usability & UI/UX** | Enterprise minimalist design without emojis or clutter | Visual inspection against design palette | 100% adherence to `#172B4D` / `#2563EB` / `#F5F7FA` palette |
| **NFR-06** | **Privacy** | No real PII or sensitive credentials in repository | Repository & CSV inspection | 100% synthetic identifiers; `.gitignore` enforced |

## 7. Data Requirements
- **Fact Grain:** 1 row per returned order item (`Return_ID` primary key).
- **Date Range:** `2024-01-01` to `2025-12-31`.
- **Currency:** INR (`₹` / `INR`), formatted with Indian numbering conventions in UI displays.
- **Legitimate Nulls:** `Days_To_Refund` is legitimately `NULL` when `Refund_Status` is `Pending`, `Processing`, `Rejected`, or `Not Applicable`.

## 8. System Constraints
- No SQLite-specific SQL syntax; all SQL must adhere to Oracle SQL standards (`VARCHAR2`, `NUMBER`, `DATE`, `NVL`, `MEDIAN`, `RANK()`, `LAG()`).
- No hard-coded KPI numbers in notebooks, Streamlit, or insight documents.

## 9. Acceptance Criteria
1. All Python scripts execute cleanly from start to finish with exit code 0.
2. `data/clean/` contains 7 validated CSV files with 0 orphan foreign keys and 0 duplicate primary keys.
3. Jupyter Notebook executes end-to-end via `nbconvert --execute` without errors.
4. Streamlit application launches and updates all KPIs, charts, insights, and downloadable tables dynamically on filter changes.
5. All documentation files (`docs/`, `powerbi/`, `README.md`) are complete and internally consistent.
