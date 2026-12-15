"""
ShopSphere Retail Intelligence Platform
Product Return and Refund Analysis — Enterprise Streamlit Application
"""

from pathlib import Path
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# -----------------------------------------------------------------------------
# Page Config & Corporate Palette
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="ShopSphere | Product Return & Refund Analytics",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAVY = "#172B4D"
BLUE = "#2563EB"
TEAL = "#0F766E"
AMBER = "#D97706"
RED = "#DC2626"
GREEN = "#15803D"
SLATE = "#64748B"
BORDER = "#E2E8F0"
BG_PRIMARY = "#F5F7FA"
BG_CARD = "#FFFFFF"
BG_MUTED = "#F1F5F9"

STATUS_COLORS = {
    "Completed": TEAL,
    "Approved": BLUE,
    "Processing": AMBER,
    "Pending": AMBER,
    "Requested": SLATE,
    "Rejected": RED,
    "Cancelled": "#94A3B8",
    "Not Applicable": "#CBD5E1",
}

PAGES = [
    "Executive Overview",
    "Return Analytics",
    "Refund Analytics",
    "Product Performance",
    "Customer Insights",
    "Regional Analysis",
    "Data Explorer",
    "Methodology",
]

# -----------------------------------------------------------------------------
# Custom Enterprise SaaS CSS
# -----------------------------------------------------------------------------
st.markdown(
    f"""
    <style>
    /* Global App Canvas */
    .stApp {{
        background-color: {BG_PRIMARY};
        color: {NAVY};
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    }}
    .block-container {{
        padding-top: 1.5rem;
        padding-bottom: 2.5rem;
        max-width: 1440px;
    }}

    /* Visible Top Navbar / Streamlit Header */
    header[data-testid="stHeader"] {{
        background-color: {BG_CARD};
        border-bottom: 1px solid {BORDER};
    }}
    header[data-testid="stHeader"] * {{
        color: {NAVY} !important;
    }}

    /* Sleek Dark Navy Sidebar */
    section[data-testid="stSidebar"] {{
        background-color: {NAVY};
        border-right: 1px solid #0F1E36;
        width: 260px !important;
    }}
    section[data-testid="stSidebar"] .block-container {{
        padding-top: 1.25rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }}

    /* Brand Identity */
    .brand-box {{
        display: flex;
        align-items: center;
        gap: 0.7rem;
        padding: 0.25rem 0.25rem 1.1rem 0.25rem;
        border-bottom: 1px solid rgba(255, 255, 255, 0.12);
        margin-bottom: 1rem;
    }}
    .brand-mark {{
        width: 34px;
        height: 34px;
        border-radius: 8px;
        background: {BLUE};
        color: #FFFFFF;
        font-weight: 800;
        font-size: 0.95rem;
        display: flex;
        align-items: center;
        justify-content: center;
        letter-spacing: 0.04em;
        flex-shrink: 0;
    }}
    .brand-title {{
        font-size: 1.05rem;
        font-weight: 700;
        letter-spacing: 0.1em;
        color: #FFFFFF !important;
        margin: 0;
        line-height: 1.1;
    }}
    .brand-sub {{
        font-size: 0.72rem;
        color: #94A3B8 !important;
        margin: 0.15rem 0 0 0;
    }}

    .nav-section-label {{
        font-size: 0.68rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #94A3B8 !important;
        margin: 0.25rem 0 0.45rem 0.4rem;
    }}

    /* Sidebar Navigation Radio -> Sleek Nav Pills */
    section[data-testid="stSidebar"] div[role="radiogroup"] {{
        gap: 0.25rem;
    }}
    section[data-testid="stSidebar"] div[role="radiogroup"] label {{
        background-color: transparent;
        border-radius: 7px;
        padding: 0.48rem 0.75rem;
        margin: 0;
        transition: background-color 0.15s ease;
        cursor: pointer;
    }}
    section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {{
        background-color: rgba(255, 255, 255, 0.08);
    }}
    section[data-testid="stSidebar"] div[role="radiogroup"] label p {{
        color: #E2E8F0 !important;
        font-size: 0.88rem !important;
        font-weight: 500 !important;
    }}
    section[data-testid="stSidebar"] div[role="radiogroup"] label[data-checked="true"],
    section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {{
        background-color: {BLUE} !important;
    }}
    section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {{
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }}
    /* Hide default radio circle for clean nav look */
    section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {{
        display: none;
    }}

    /* Sidebar Summary & Reset Button */
    .sidebar-summary {{
        background-color: rgba(255, 255, 255, 0.06);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 8px;
        padding: 0.8rem 0.9rem;
        margin-top: 1rem;
        margin-bottom: 0.75rem;
    }}
    .sidebar-summary-title {{
        font-size: 0.68rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.07em;
        color: #94A3B8 !important;
        margin-bottom: 0.4rem;
    }}
    .sidebar-summary-item {{
        font-size: 0.78rem;
        color: #E2E8F0 !important;
        line-height: 1.5;
    }}
    section[data-testid="stSidebar"] .stButton > button {{
        background-color: {BLUE} !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 7px !important;
        font-weight: 600 !important;
        font-size: 0.84rem !important;
        padding: 0.5rem 0.75rem !important;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.2);
    }}
    section[data-testid="stSidebar"] .stButton > button:hover {{
        background-color: #1D4ED8 !important;
    }}
    section[data-testid="stSidebar"] .stButton > button p {{
        color: #FFFFFF !important;
    }}

    /* Modern Top Header */
    .top-header {{
        background-color: {BG_CARD};
        border: 1px solid {BORDER};
        border-radius: 10px;
        padding: 1.1rem 1.4rem;
        margin-bottom: 0.9rem;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 0.75rem;
    }}
    .header-eyebrow {{
        font-size: 0.68rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: {BLUE};
        margin: 0 0 0.15rem 0;
    }}
    .header-title {{
        font-size: 1.35rem;
        font-weight: 700;
        color: {NAVY};
        margin: 0;
        line-height: 1.2;
    }}
    .header-desc {{
        font-size: 0.84rem;
        color: {SLATE};
        margin: 0.2rem 0 0 0;
    }}
    .header-meta {{
        display: flex;
        flex-direction: column;
        align-items: flex-end;
        gap: 0.35rem;
    }}
    .meta-pill {{
        background-color: {BG_MUTED};
        border: 1px solid {BORDER};
        border-radius: 6px;
        padding: 0.28rem 0.65rem;
        font-size: 0.76rem;
        color: {NAVY};
        font-weight: 500;
    }}

    /* Filter Bar Expander Styling */
    div[data-testid="stExpander"] {{
        background-color: {BG_CARD};
        border: 1px solid {BORDER} !important;
        border-radius: 10px !important;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
        margin-bottom: 1.1rem;
    }}
    div[data-testid="stExpander"] summary p {{
        font-size: 0.86rem;
        font-weight: 600;
        color: {NAVY};
    }}

    /* KPI Cards */
    .kpi-card {{
        background-color: {BG_CARD};
        border: 1px solid {BORDER};
        border-top: 3px solid {BLUE};
        border-radius: 10px;
        padding: 1.05rem 1.2rem;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.06), 0 1px 2px rgba(15, 23, 42, 0.04);
        height: 100%;
    }}
    .kpi-card.teal {{ border-top-color: {TEAL}; }}
    .kpi-card.amber {{ border-top-color: {AMBER}; }}
    .kpi-card.red {{ border-top-color: {RED}; }}
    .kpi-label {{
        font-size: 0.72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: {SLATE};
        margin-bottom: 0.4rem;
    }}
    .kpi-value {{
        font-size: 1.65rem;
        font-weight: 700;
        color: {NAVY};
        font-variant-numeric: tabular-nums;
        line-height: 1.15;
        margin-bottom: 0.35rem;
    }}
    .kpi-sub {{
        font-size: 0.78rem;
        color: {SLATE};
    }}

    /* Chart & Content Cards */
    div[data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: {BG_CARD};
        border: 1px solid {BORDER} !important;
        border-radius: 10px !important;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
        padding: 0.35rem 0.6rem;
    }}

    /* Insight Boxes */
    .insight-box {{
        background-color: {BG_CARD};
        border: 1px solid {BORDER};
        border-left: 4px solid {BLUE};
        border-radius: 8px;
        padding: 0.95rem 1.15rem;
        margin-bottom: 0.75rem;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
        font-size: 0.88rem;
        line-height: 1.45;
    }}
    .insight-box.rec {{
        border-left-color: {TEAL};
        background-color: #F8FAFC;
    }}
    .insight-tag {{
        font-size: 0.68rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: {BLUE};
        margin-bottom: 0.25rem;
    }}
    .insight-box.rec .insight-tag {{
        color: {TEAL};
    }}

    .section-title {{
        font-size: 0.98rem;
        font-weight: 700;
        color: {NAVY};
        margin: 1.1rem 0 0.7rem 0;
        padding-bottom: 0.35rem;
        border-bottom: 1px solid {BORDER};
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


# -----------------------------------------------------------------------------
# Formatting & Data Loading Helpers
# -----------------------------------------------------------------------------
def format_inr(amount: float) -> str:
    """Format numeric value using Indian Rupee numbering conventions."""
    if pd.isna(amount):
        return "INR 0"
    neg = amount < 0
    amount = abs(float(amount))
    if amount >= 1e7:
        res = f"INR {amount / 1e7:,.2f} Cr"
    elif amount >= 1e5:
        res = f"INR {amount / 1e5:,.2f} L"
    else:
        res = f"INR {amount:,.0f}"
    return f"-{res}" if neg else res


def safe_div(num: float, den: float) -> float:
    return float(num / den) if den and den != 0 else 0.0


def style_plotly(fig: go.Figure, height: int = 370) -> go.Figure:
    """Apply clean corporate Plotly styling with zero title/legend overlap."""
    fig.update_layout(
        paper_bgcolor=BG_CARD,
        plot_bgcolor=BG_CARD,
        font=dict(family="Inter, Segoe UI, sans-serif", color=NAVY, size=12),
        title=dict(
            font=dict(size=14, color=NAVY),
            x=0.01,
            y=0.96,
            xanchor="left",
            yanchor="top",
        ),
        margin=dict(l=16, r=16, t=68, b=24),
        height=height,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="right",
            x=1,
            font=dict(size=11),
            bgcolor="rgba(255,255,255,0)",
        ),
    )
    fig.update_xaxes(showgrid=False, linecolor=BORDER, tickfont=dict(size=11, color=SLATE))
    fig.update_yaxes(gridcolor=BG_MUTED, linecolor=BORDER, tickfont=dict(size=11, color=SLATE))
    return fig


def render_kpi_card(label: str, value: str, sub: str, accent: str = ""):
    st.markdown(
        f"""
        <div class="kpi-card {accent}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


@st.cache_data
def load_data():
    base_dir = Path(__file__).resolve().parent.parent
    clean_dir = base_dir / "data" / "clean"
    fact = pd.read_csv(clean_dir / "fact_product_return.csv")
    dim_order = pd.read_csv(clean_dir / "dim_order.csv")
    dim_product = pd.read_csv(clean_dir / "dim_product.csv")
    dim_region = pd.read_csv(clean_dir / "dim_region.csv")
    dim_reason = pd.read_csv(clean_dir / "dim_return_reason.csv")

    fact["Return_Date_DT"] = pd.to_datetime(fact["Return_Date"])
    fact["Purchase_Date_DT"] = pd.to_datetime(fact["Purchase_Date"])
    fact["Year_Month"] = fact["Return_Date_DT"].dt.to_period("M").astype(str)

    dim_order["Purchase_Date_DT"] = pd.to_datetime(dim_order["Purchase_Date"])
    dim_order = dim_order.merge(
        dim_product[["Product_ID", "Product_Category", "Product_Subcategory"]],
        left_on="Primary_Product_ID",
        right_on="Product_ID",
        how="left",
    )
    fact = fact.merge(
        dim_region[["Region_ID", "State", "City_Tier", "Logistics_Hub"]],
        on="Region_ID",
        how="left",
    ).merge(
        dim_reason[["Reason_ID", "Reason_Category", "Is_Controllable"]],
        on="Reason_ID",
        how="left",
    )
    return fact, dim_order, dim_product, dim_region, dim_reason


fact_df, order_df, prod_df, region_df, reason_df = load_data()

if "reset_counter" not in st.session_state:
    st.session_state.reset_counter = 0

# -----------------------------------------------------------------------------
# Sleek, Compact Sidebar Navigation
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        """
        <div class="brand-box">
            <div class="brand-mark">SS</div>
            <div>
                <p class="brand-title">SHOPSPHERE</p>
                <p class="brand-sub">Retail Intelligence Platform</p>
            </div>
        </div>
        <div class="nav-section-label">Analytics Workspace</div>
        """,
        unsafe_allow_html=True,
    )

    selected_page = st.radio("Navigation", PAGES, label_visibility="collapsed")

    st.markdown(
        f"""
        <div class="sidebar-summary">
            <div class="sidebar-summary-title">Warehouse Scope</div>
            <div class="sidebar-summary-item"><strong>Horizon:</strong> Jan 2024 – Dec 2025</div>
            <div class="sidebar-summary-item"><strong>Orders:</strong> {len(order_df):,}</div>
            <div class="sidebar-summary-item"><strong>Returns:</strong> {len(fact_df):,}</div>
            <div class="sidebar-summary-item"><strong>Currency:</strong> INR</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("Reset All Filters", width="stretch"):
        st.session_state.reset_counter += 1
        st.rerun()

# -----------------------------------------------------------------------------
# Modern Top Header & Integrated Filter Bar
# -----------------------------------------------------------------------------
rc = st.session_state.reset_counter
min_dt = fact_df["Return_Date_DT"].min().date()
max_dt = fact_df["Return_Date_DT"].max().date()

all_cats = sorted(fact_df["Product_Category"].unique())
all_regions = sorted(fact_df["Region"].unique())
all_channels = sorted(fact_df["Sales_Channel"].unique())
all_segments = sorted(fact_df["Customer_Segment"].unique())
all_ret_status = sorted(fact_df["Return_Status"].unique())
all_ref_status = sorted(fact_df["Refund_Status"].unique())

# Placeholder for header (rendered after filter evaluation so record count is live)
header_placeholder = st.empty()

with st.expander("Filter Controls — Refine by Date, Category, Region, Channel, Segment & Status", expanded=False):
    f1, f2, f3, f4 = st.columns(4)
    with f1:
        date_range = st.date_input(
            "Return Date Range",
            value=(min_dt, max_dt),
            min_value=min_dt,
            max_value=max_dt,
            key=f"date_{rc}",
        )
    with f2:
        sel_cats = st.multiselect(
            "Product Category",
            all_cats,
            default=[],
            placeholder="All Categories",
            key=f"cat_{rc}",
        )
    with f3:
        active_cat_scope = sel_cats if sel_cats else all_cats
        avail_subcats = sorted(
            fact_df[fact_df["Product_Category"].isin(active_cat_scope)]["Product_Subcategory"].unique()
        )
        sel_subcats = st.multiselect(
            "Product Subcategory",
            avail_subcats,
            default=[],
            placeholder="All Subcategories",
            key=f"subcat_{rc}",
        )
    with f4:
        sel_regions = st.multiselect(
            "Region",
            all_regions,
            default=[],
            placeholder="All Regions",
            key=f"reg_{rc}",
        )

    f5, f6, f7, f8 = st.columns(4)
    with f5:
        sel_channels = st.multiselect(
            "Sales Channel",
            all_channels,
            default=[],
            placeholder="All Channels",
            key=f"chan_{rc}",
        )
    with f6:
        sel_segments = st.multiselect(
            "Customer Segment",
            all_segments,
            default=[],
            placeholder="All Segments",
            key=f"seg_{rc}",
        )
    with f7:
        sel_ret_status = st.multiselect(
            "Return Status",
            all_ret_status,
            default=[],
            placeholder="All Return Statuses",
            key=f"ret_{rc}",
        )
    with f8:
        sel_ref_status = st.multiselect(
            "Refund Status",
            all_ref_status,
            default=[],
            placeholder="All Refund Statuses",
            key=f"ref_{rc}",
        )

# Resolve effective filters (empty multiselect = All)
active_cats = sel_cats if sel_cats else all_cats
active_subcats = sel_subcats if sel_subcats else avail_subcats
active_regions = sel_regions if sel_regions else all_regions
active_channels = sel_channels if sel_channels else all_channels
active_segments = sel_segments if sel_segments else all_segments
active_ret_status = sel_ret_status if sel_ret_status else all_ret_status
active_ref_status = sel_ref_status if sel_ref_status else all_ref_status

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_dt, end_dt = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
else:
    start_dt, end_dt = pd.Timestamp(min_dt), pd.Timestamp(max_dt)

f_fact = fact_df[
    (fact_df["Return_Date_DT"] >= start_dt)
    & (fact_df["Return_Date_DT"] <= end_dt)
    & (fact_df["Product_Category"].isin(active_cats))
    & (fact_df["Product_Subcategory"].isin(active_subcats))
    & (fact_df["Region"].isin(active_regions))
    & (fact_df["Sales_Channel"].isin(active_channels))
    & (fact_df["Customer_Segment"].isin(active_segments))
    & (fact_df["Return_Status"].isin(active_ret_status))
    & (fact_df["Refund_Status"].isin(active_ref_status))
].copy()

f_orders = order_df[
    (order_df["Purchase_Date_DT"] >= start_dt)
    & (order_df["Purchase_Date_DT"] <= end_dt)
    & (order_df["Product_Category"].isin(active_cats))
    & (order_df["Product_Subcategory"].isin(active_subcats))
    & (order_df["Region"].isin(active_regions))
    & (order_df["Sales_Channel"].isin(active_channels))
].copy()

page_descriptions = {
    "Executive Overview": "High-level return volume, financial refund exposure, and category performance.",
    "Return Analytics": "Deep dive into return reasons, operational controllability, and monthly dynamics.",
    "Refund Analytics": "Refund processing turnaround, SLA bottlenecks, and settlement outcomes.",
    "Product Performance": "SKU-level rankings, subcategory return rates, and supplier quality scorecards.",
    "Customer Insights": "Segment-level return behavior, expedited refund coverage, and order channels.",
    "Regional Analysis": "Zone, state, and city-tier return concentration and logistics hub delays.",
    "Data Explorer": "Searchable, paginated transaction table with dynamic CSV export.",
    "Methodology": "Star schema design, KPI formulas, data quality audit summary, and scope.",
}

header_placeholder.markdown(
    f"""
    <div class="top-header">
        <div>
            <p class="header-eyebrow">Product Return &amp; Refund Analysis</p>
            <p class="header-title">{selected_page}</p>
            <p class="header-desc">{page_descriptions[selected_page]}</p>
        </div>
        <div class="header-meta">
            <span class="meta-pill"><strong>Period:</strong> {start_dt.strftime('%d %b %Y')} – {end_dt.strftime('%d %b %Y')}</span>
            <span class="meta-pill"><strong>Active Scope:</strong> {len(f_fact):,} returns | {len(f_orders):,} orders</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Empty-State Handling (skip for Methodology)
if f_fact.empty and selected_page != "Methodology":
    st.warning(
        "No return records match the selected filter combination. "
        "Please adjust the Filter Controls above or click 'Reset All Filters' in the sidebar."
    )
    st.stop()

# -----------------------------------------------------------------------------
# Shared KPI Calculations (Dynamic)
# -----------------------------------------------------------------------------
total_orders = int(f_orders["Order_ID"].nunique())
sold_units = int(f_orders["Total_Units"].sum())
sales_value = float(f_orders["Order_Value"].sum())
total_returns = int(f_fact["Return_ID"].nunique())
returned_units = int(f_fact["Quantity"].sum())
return_rate = safe_div(returned_units, sold_units) * 100.0

comp_df = f_fact[f_fact["Refund_Status"] == "Completed"]
total_refund = float(comp_df["Refund_Amount"].sum())
avg_refund = safe_div(total_refund, len(comp_df))
approved_cnt = int(f_fact["Return_Status"].isin(["Approved", "Completed"]).sum())
decided_cnt = int(f_fact["Return_Status"].isin(["Approved", "Completed", "Rejected"]).sum())
refund_comp_rate = safe_div(len(comp_df), approved_cnt) * 100.0
approval_rate = safe_div(approved_cnt, decided_cnt) * 100.0
avg_days_refund = float(comp_df["Days_To_Refund"].mean()) if not comp_df.empty else 0.0
return_val_pct = safe_div(total_refund, sales_value) * 100.0

# -----------------------------------------------------------------------------
# PAGE 1: EXECUTIVE OVERVIEW
# -----------------------------------------------------------------------------
if selected_page == "Executive Overview":
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_kpi_card("Total Return Requests", f"{total_returns:,}", f"Across {total_orders:,} filtered orders")
    with c2:
        render_kpi_card("Unit Return Rate", f"{return_rate:.2f}%", f"{returned_units:,} returned / {sold_units:,} sold", "amber")
    with c3:
        render_kpi_card("Total Completed Refund", format_inr(total_refund), f"{return_val_pct:.2f}% of filtered sales value", "red")
    with c4:
        render_kpi_card("Avg Days to Refund", f"{avg_days_refund:.1f} days", f"Completion rate: {refund_comp_rate:.1f}%", "teal")

    st.markdown("<div style='height:0.75rem'></div>", unsafe_allow_html=True)
    col_l, col_r = st.columns([3, 2])

    with col_l:
        with st.container(border=True):
            monthly = (
                f_fact.groupby("Year_Month")
                .agg(
                    Returns=("Return_ID", "count"),
                    Refund_INR=("Refund_Amount", lambda s: s[f_fact.loc[s.index, "Refund_Status"] == "Completed"].sum()),
                )
                .reset_index()
                .sort_values("Year_Month")
            )
            fig = go.Figure()
            fig.add_trace(go.Bar(x=monthly["Year_Month"], y=monthly["Refund_INR"], name="Completed Refund (INR)", marker_color="#BFDBFE", yaxis="y2"))
            fig.add_trace(go.Scatter(x=monthly["Year_Month"], y=monthly["Returns"], name="Return Requests", line=dict(color=BLUE, width=2.5), mode="lines+markers"))
            fig.update_layout(
                title="Monthly Return Requests & Refund Exposure",
                yaxis=dict(title="Return Requests"),
                yaxis2=dict(title="Refund (INR)", overlaying="y", side="right", showgrid=False),
            )
            st.plotly_chart(style_plotly(fig), width="stretch")

    with col_r:
        with st.container(border=True):
            cat_vol = f_fact.groupby("Product_Category")["Return_ID"].count().reset_index(name="Returns").sort_values("Returns")
            fig2 = px.bar(cat_vol, x="Returns", y="Product_Category", orientation="h", title="Return Volume by Category", color_discrete_sequence=[BLUE])
            fig2.update_yaxes(title=None)
            st.plotly_chart(style_plotly(fig2), width="stretch")

    col_b1, col_b2 = st.columns(2)
    with col_b1:
        with st.container(border=True):
            rsn = f_fact.groupby("Return_Reason")["Return_ID"].count().reset_index(name="Count").sort_values("Count")
            fig3 = px.bar(rsn, x="Count", y="Return_Reason", orientation="h", title="Return Reason Distribution", color_discrete_sequence=[NAVY])
            fig3.update_yaxes(title=None)
            st.plotly_chart(style_plotly(fig3), width="stretch")
    with col_b2:
        with st.container(border=True):
            reg_exp = (
                f_fact[f_fact["Refund_Status"] == "Completed"]
                .groupby("Region")["Refund_Amount"]
                .sum()
                .reset_index()
                .sort_values("Refund_Amount", ascending=False)
            )
            fig4 = px.bar(reg_exp, x="Region", y="Refund_Amount", title="Completed Refund Exposure by Region (INR)", color_discrete_sequence=[TEAL])
            st.plotly_chart(style_plotly(fig4), width="stretch")

    st.markdown('<div class="section-title">Dynamic Business Insights</div>', unsafe_allow_html=True)
    top_cat = f_fact["Product_Category"].value_counts().idxmax()
    top_cat_cnt = int(f_fact["Product_Category"].value_counts().max())
    top_rsn = f_fact["Return_Reason"].value_counts().idxmax()
    top_rsn_pct = safe_div(int(f_fact["Return_Reason"].value_counts().max()), total_returns) * 100
    top_reg = f_fact["Region"].value_counts().idxmax()

    ic1, ic2 = st.columns(2)
    with ic1:
        st.markdown(
            f"""
            <div class="insight-box">
                <div class="insight-tag">Measured Result — Category &amp; Region</div>
                <strong>{top_cat}</strong> leads return volume with <strong>{top_cat_cnt:,}</strong> requests, while <strong>{top_reg}</strong> accounts for the highest regional volume in the current view.
            </div>
            <div class="insight-box">
                <div class="insight-tag">Measured Result — Primary Driver</div>
                <strong>{top_rsn}</strong> is the #1 return reason ({top_rsn_pct:.1f}% of filtered returns), with total completed refund exposure of <strong>{format_inr(total_refund)}</strong>.
            </div>
            """,
            unsafe_allow_html=True,
        )
    with ic2:
        st.markdown(
            f"""
            <div class="insight-box rec">
                <div class="insight-tag">Operational Recommendation — Quality &amp; Sizing</div>
                Prioritize pre-dispatch quality checks and interactive sizing/specification guides for <strong>{top_cat}</strong> to reduce controllable returns.
            </div>
            <div class="insight-box rec">
                <div class="insight-tag">Operational Recommendation — Refund SLA</div>
                Current average refund turnaround is <strong>{avg_days_refund:.1f} days</strong>; automate low-value approvals to bring SLA under 5 days.
            </div>
            """,
            unsafe_allow_html=True,
        )

# -----------------------------------------------------------------------------
# PAGE 2: RETURN ANALYTICS
# -----------------------------------------------------------------------------
elif selected_page == "Return Analytics":
    c1, c2, c3, c4 = st.columns(4)
    ctrl_cnt = int((f_fact["Is_Controllable"] == "Yes").sum())
    ctrl_pct = safe_div(ctrl_cnt, total_returns) * 100
    with c1:
        render_kpi_card("Return Approval Rate", f"{approval_rate:.1f}%", f"{approved_cnt:,} approved of {decided_cnt:,} decided", "teal")
    with c2:
        render_kpi_card("Controllable Returns", f"{ctrl_pct:.1f}%", f"{ctrl_cnt:,} addressable requests", "amber")
    with c3:
        render_kpi_card("Avg Days to Return", f"{f_fact['Days_To_Return'].mean():.1f} days", "Purchase to return request")
    with c4:
        rej_cnt = int((f_fact["Return_Status"] == "Rejected").sum())
        render_kpi_card("Rejected Returns", f"{rej_cnt:,}", f"{safe_div(rej_cnt, total_returns)*100:.1f}% of all requests", "red")

    st.markdown("<div style='height:0.75rem'></div>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            rs_dist = f_fact.groupby(["Return_Status", "Reason_Category"])["Return_ID"].count().reset_index(name="Count")
            fig = px.bar(rs_dist, x="Return_Status", y="Count", color="Reason_Category", title="Return Status by Reason Category", color_discrete_sequence=[BLUE, TEAL, AMBER, NAVY, SLATE])
            st.plotly_chart(style_plotly(fig), width="stretch")
    with col2:
        with st.container(border=True):
            cond_rsn = f_fact.groupby(["Product_Condition", "Return_Status"])["Return_ID"].count().reset_index(name="Count")
            fig2 = px.bar(cond_rsn, x="Product_Condition", y="Count", color="Return_Status", title="Product Condition vs. Return Status", color_discrete_map=STATUS_COLORS)
            st.plotly_chart(style_plotly(fig2), width="stretch")

# -----------------------------------------------------------------------------
# PAGE 3: REFUND ANALYTICS
# -----------------------------------------------------------------------------
elif selected_page == "Refund Analytics":
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_kpi_card("Total Completed Refund", format_inr(total_refund), f"{len(comp_df):,} settled refunds", "red")
    with c2:
        render_kpi_card("Average Refund Amount", format_inr(avg_refund), "Per completed refund")
    with c3:
        render_kpi_card("Refund Completion Rate", f"{refund_comp_rate:.1f}%", "Completed / Approved requests", "teal")
    with c4:
        pend_ref = int(f_fact["Refund_Status"].isin(["Pending", "Processing"]).sum())
        render_kpi_card("Open Refund Queue", f"{pend_ref:,}", "Pending or Processing", "amber")

    st.markdown("<div style='height:0.75rem'></div>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            if not comp_df.empty:
                fig = px.histogram(comp_df, x="Days_To_Refund", nbins=20, title="Distribution of Refund Processing Time (Days)", color_discrete_sequence=[BLUE])
                st.plotly_chart(style_plotly(fig), width="stretch")
            else:
                st.info("No completed refunds in the current filter selection.")
    with col2:
        with st.container(border=True):
            ch_ref = (
                comp_df.groupby("Sales_Channel")["Days_To_Refund"]
                .mean()
                .reset_index()
                .sort_values("Days_To_Refund", ascending=False)
            )
            fig2 = px.bar(ch_ref, x="Sales_Channel", y="Days_To_Refund", title="Average Days to Refund by Sales Channel", color_discrete_sequence=[AMBER])
            st.plotly_chart(style_plotly(fig2), width="stretch")

    with st.container(border=True):
        ref_stat = f_fact.groupby("Refund_Status")["Return_ID"].count().reset_index(name="Count")
        fig3 = px.pie(ref_stat, names="Refund_Status", values="Count", hole=0.48, title="Refund Status Breakdown", color="Refund_Status", color_discrete_map=STATUS_COLORS)
        st.plotly_chart(style_plotly(fig3, height=340), width="stretch")

# -----------------------------------------------------------------------------
# PAGE 4: PRODUCT PERFORMANCE
# -----------------------------------------------------------------------------
elif selected_page == "Product Performance":
    sold_cat = f_orders.groupby("Product_Category")["Total_Units"].sum()
    ret_cat = f_fact.groupby("Product_Category").agg(
        Return_Requests=("Return_ID", "count"),
        Returned_Units=("Quantity", "sum"),
        Refund_INR=("Refund_Amount", lambda s: s[f_fact.loc[s.index, "Refund_Status"] == "Completed"].sum()),
    )
    ret_cat["Sold_Units"] = sold_cat
    ret_cat["Return_Rate_Pct"] = (ret_cat["Returned_Units"] / ret_cat["Sold_Units"].replace(0, np.nan) * 100).fillna(0).round(2)
    ret_cat = ret_cat.reset_index().sort_values("Return_Rate_Pct", ascending=True)

    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            fig = px.bar(ret_cat, x="Return_Rate_Pct", y="Product_Category", orientation="h", title="Unit Return Rate (%) by Category", color_discrete_sequence=[RED])
            fig.update_yaxes(title=None)
            st.plotly_chart(style_plotly(fig), width="stretch")
    with col2:
        with st.container(border=True):
            sub_vol = f_fact.groupby("Product_Subcategory")["Return_ID"].count().nlargest(10).reset_index(name="Returns").sort_values("Returns")
            fig2 = px.bar(sub_vol, x="Returns", y="Product_Subcategory", orientation="h", title="Top 10 Subcategories by Return Volume", color_discrete_sequence=[BLUE])
            fig2.update_yaxes(title=None)
            st.plotly_chart(style_plotly(fig2), width="stretch")

    with st.container(border=True):
        st.markdown('<div class="section-title">Supplier Quality Scorecard</div>', unsafe_allow_html=True)
        sup_df = (
            f_fact.groupby("Supplier")
            .agg(
                Total_Returns=("Return_ID", "count"),
                Defect_Returns=("Return_Reason", lambda s: s.isin(["Defective Product", "Missing Components"]).sum()),
                Refund_Exposure_INR=("Refund_Amount", lambda s: s[f_fact.loc[s.index, "Refund_Status"] == "Completed"].sum()),
                Avg_Days_To_Refund=("Days_To_Refund", "mean"),
            )
            .reset_index()
            .sort_values("Defect_Returns", ascending=False)
        )
        sup_df["Defect_Share_Pct"] = (sup_df["Defect_Returns"] / sup_df["Total_Returns"] * 100).round(1)
        sup_df["Avg_Days_To_Refund"] = sup_df["Avg_Days_To_Refund"].round(2)
        st.dataframe(
            sup_df,
            width="stretch",
            hide_index=True,
            column_config={
                "Total_Returns": st.column_config.NumberColumn("Total Returns", format="%d"),
                "Defect_Returns": st.column_config.NumberColumn("Defect Returns", format="%d"),
                "Defect_Share_Pct": st.column_config.NumberColumn("Defect Share (%)", format="%.1f%%"),
                "Refund_Exposure_INR": st.column_config.NumberColumn("Refund Exposure (INR)", format="INR %,.0f"),
                "Avg_Days_To_Refund": st.column_config.NumberColumn("Avg Days to Refund", format="%.2f"),
            },
        )

# -----------------------------------------------------------------------------
# PAGE 5: CUSTOMER INSIGHTS
# -----------------------------------------------------------------------------
elif selected_page == "Customer Insights":
    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            seg_df = (
                f_fact.groupby("Customer_Segment")
                .agg(Returns=("Return_ID", "count"), Avg_Refund=("Refund_Amount", "mean"))
                .reset_index()
            )
            fig = px.bar(seg_df, x="Customer_Segment", y="Returns", title="Return Volume by Customer Segment", color_discrete_sequence=[BLUE])
            st.plotly_chart(style_plotly(fig), width="stretch")
    with col2:
        with st.container(border=True):
            chan_df = f_fact.groupby(["Sales_Channel", "Customer_Segment"])["Return_ID"].count().reset_index(name="Returns")
            fig2 = px.bar(chan_df, x="Sales_Channel", y="Returns", color="Customer_Segment", title="Sales Channel vs. Customer Segment", color_discrete_sequence=[NAVY, BLUE, TEAL, AMBER])
            st.plotly_chart(style_plotly(fig2), width="stretch")

    with st.container(border=True):
        exp_df = f_fact.groupby(["Customer_Segment", "Is_Expedited_Refund"])["Return_ID"].count().reset_index(name="Count")
        fig3 = px.bar(exp_df, x="Customer_Segment", y="Count", color="Is_Expedited_Refund", barmode="group", title="Expedited Refund Eligibility by Segment", color_discrete_sequence=[TEAL, SLATE])
        st.plotly_chart(style_plotly(fig3, height=340), width="stretch")

# -----------------------------------------------------------------------------
# PAGE 6: REGIONAL ANALYSIS
# -----------------------------------------------------------------------------
elif selected_page == "Regional Analysis":
    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            piv = f_fact.pivot_table(index="Product_Category", columns="Region", values="Return_ID", aggfunc="count", fill_value=0)
            fig = px.imshow(piv, text_auto=True, color_continuous_scale="Blues", title="Return Volume Heatmap: Category vs. Region")
            st.plotly_chart(style_plotly(fig, height=390), width="stretch")
    with col2:
        with st.container(border=True):
            tier_df = (
                f_fact.groupby("City_Tier")
                .agg(Returns=("Return_ID", "count"), Avg_Days=("Days_To_Refund", "mean"))
                .reset_index()
            )
            fig2 = px.bar(tier_df, x="City_Tier", y="Returns", title="Return Volume by City Tier", color_discrete_sequence=[TEAL])
            st.plotly_chart(style_plotly(fig2, height=390), width="stretch")

    with st.container(border=True):
        st.markdown('<div class="section-title">State &amp; Logistics Hub Performance</div>', unsafe_allow_html=True)
        st_df = (
            f_fact.groupby(["Region", "State", "Logistics_Hub"])
            .agg(
                Return_Requests=("Return_ID", "count"),
                Completed_Refund_INR=("Refund_Amount", lambda s: s[f_fact.loc[s.index, "Refund_Status"] == "Completed"].sum()),
                Avg_Days_To_Refund=("Days_To_Refund", "mean"),
            )
            .reset_index()
            .sort_values("Return_Requests", ascending=False)
        )
        st_df["Avg_Days_To_Refund"] = st_df["Avg_Days_To_Refund"].round(2)
        st.dataframe(
            st_df,
            width="stretch",
            hide_index=True,
            column_config={
                "Return_Requests": st.column_config.NumberColumn("Return Requests", format="%d"),
                "Completed_Refund_INR": st.column_config.NumberColumn("Completed Refund (INR)", format="INR %,.0f"),
                "Avg_Days_To_Refund": st.column_config.NumberColumn("Avg Days to Refund", format="%.2f"),
            },
        )

# -----------------------------------------------------------------------------
# PAGE 7: DATA EXPLORER
# -----------------------------------------------------------------------------
elif selected_page == "Data Explorer":
    default_cols = [
        "Return_ID", "Return_Date", "Product_Category", "Product_Subcategory",
        "Return_Reason", "Return_Status", "Refund_Status", "Refund_Amount",
        "Region", "Sales_Channel", "Customer_Segment", "Supplier", "Days_To_Refund",
    ]
    all_cols = [c for c in f_fact.columns if c not in {"Return_Date_DT", "Purchase_Date_DT", "Year_Month"}]

    with st.container(border=True):
        c_search, c_cols = st.columns([1, 2])
        with c_search:
            search_txt = st.text_input("Search (Return_ID, Supplier, Subcategory)", "")
        with c_cols:
            sel_cols = st.multiselect("Visible Columns", all_cols, default=default_cols)

        exp_df = f_fact.copy()
        if search_txt.strip():
            q = search_txt.strip().lower()
            mask = (
                exp_df["Return_ID"].str.lower().str.contains(q, na=False)
                | exp_df["Supplier"].str.lower().str.contains(q, na=False)
                | exp_df["Product_Subcategory"].str.lower().str.contains(q, na=False)
            )
            exp_df = exp_df[mask]

        page_size = 25
        total_pages = max(1, (len(exp_df) - 1) // page_size + 1)
        p_num = st.number_input("Page", min_value=1, max_value=total_pages, value=1, step=1)
        start_idx = (p_num - 1) * page_size
        end_idx = start_idx + page_size

        active_cols = sel_cols if sel_cols else default_cols
        display_df = exp_df[active_cols].iloc[start_idx:end_idx]
        st.dataframe(
            display_df,
            width="stretch",
            hide_index=True,
            column_config={
                "Refund_Amount": st.column_config.NumberColumn("Refund Amount (INR)", format="INR %,.0f"),
                "Order_Value": st.column_config.NumberColumn("Order Value (INR)", format="INR %,.0f"),
                "Product_Price": st.column_config.NumberColumn("Product Price (INR)", format="INR %,.0f"),
                "Days_To_Refund": st.column_config.NumberColumn("Days to Refund", format="%.0f"),
            },
        )

        csv_bytes = exp_df[active_cols].to_csv(index=False).encode("utf-8")
        st.download_button(
            label=f"Download Filtered CSV ({len(exp_df):,} records)",
            data=csv_bytes,
            file_name="shopsphere_filtered_returns.csv",
            mime="text/csv",
        )

# -----------------------------------------------------------------------------
# PAGE 8: METHODOLOGY
# -----------------------------------------------------------------------------
elif selected_page == "Methodology":
    with st.container(border=True):
        st.markdown(
            """
            ### Architecture & Pipeline Methodology
            - **Data Generation (`scripts/generate_data.py`):** 7-table synthetic star schema (`seed=42`) spanning 24 months (Jan 2024 – Dec 2025) with 10 controlled data-quality anomaly types injected.
            - **Data Cleaning (`scripts/clean_data.py`):** Automated deduplication, foreign-key referential integrity enforcement, ISO date standardization, numeric range validation, and preservation of legitimate `NULL` values in `Days_To_Refund` for non-completed refunds.
            - **Database Layer (`sql/`):** Oracle SQL-compatible DDL (`oracle_schema.sql`), views (`oracle_views.sql`), and 14 analytical queries (`oracle_queries.sql`).
            - **Key KPI Formulas:**
              - **Return Rate (%)** = `(Returned Units / Sold Units) * 100`
              - **Refund Completion Rate (%)** = `(Completed Refunds / Approved Return Requests) * 100`
              - **Return Approval Rate (%)** = `(Approved + Completed Returns / Decided Returns) * 100`
              - **Return Value (%)** = `(Total Completed Refund Amount / Total Sales Value) * 100`
            - **Note on Synthetic Data:** All metrics demonstrate simulated e-commerce relationships for ShopSphere and do not represent real-world company records.
            """
        )

st.caption("Data Source: ShopSphere Cleaned Star-Schema Warehouse (data/clean/) | Currency: Indian Rupees (INR)")
