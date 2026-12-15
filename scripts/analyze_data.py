"""
analyze_data.py
Reads cleaned datasets from data/clean/, computes 12 standardized business KPIs,
exports reports/kpis.json, generates 10 publication-quality charts in reports/charts/,
and runs an exploratory baseline classification model on synthetic return outcomes.
"""

import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, precision_score, recall_score

BASE_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = BASE_DIR / "data" / "clean"
CHARTS_DIR = BASE_DIR / "reports" / "charts"
REPORTS_DIR = BASE_DIR / "reports"
CHARTS_DIR.mkdir(parents=True, exist_ok=True)

# Corporate Palette
NAVY = "#172B4D"
BLUE = "#2563EB"
TEAL = "#0F766E"
AMBER = "#D97706"
RED = "#DC2626"
SLATE = "#64748B"
BORDER = "#E2E8F0"

sns.set_theme(style="whitegrid", font_scale=1.0)
plt.rcParams.update(
    {
        "figure.facecolor": "#FFFFFF",
        "axes.facecolor": "#FFFFFF",
        "axes.edgecolor": BORDER,
        "axes.labelcolor": NAVY,
        "text.color": NAVY,
        "xtick.color": SLATE,
        "ytick.color": SLATE,
        "grid.color": "#F1F5F9",
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def safe_div(num: float, den: float) -> float:
    return float(num / den) if den and den != 0 else 0.0


def format_inr_short(x, _pos=None):
    if x >= 1e7:
        return f"INR {x/1e7:.1f}Cr"
    if x >= 1e5:
        return f"INR {x/1e5:.1f}L"
    if x >= 1e3:
        return f"INR {x/1e3:.0f}K"
    return f"INR {x:.0f}"


def compute_kpis(fact: pd.DataFrame, dim_order: pd.DataFrame, dim_product: pd.DataFrame) -> dict:
    total_orders = int(dim_order["Order_ID"].nunique())
    total_products_sold = int(dim_order["Total_Units"].sum())
    total_sales_value = float(dim_order["Order_Value"].sum())

    total_return_requests = int(fact["Return_ID"].nunique())
    returned_units = int(fact["Quantity"].sum())
    return_rate_pct = safe_div(returned_units, total_products_sold) * 100.0

    completed_refunds_df = fact[fact["Refund_Status"] == "Completed"]
    completed_refund_count = int(len(completed_refunds_df))
    total_refund_amount = float(completed_refunds_df["Refund_Amount"].sum())
    avg_refund_amount = safe_div(total_refund_amount, completed_refund_count)

    approved_refund_requests = int(fact["Return_Status"].isin(["Approved", "Completed"]).sum())
    refund_completion_rate_pct = safe_div(completed_refund_count, approved_refund_requests) * 100.0

    decided_returns = int(fact["Return_Status"].isin(["Approved", "Completed", "Rejected"]).sum())
    return_approval_rate_pct = safe_div(approved_refund_requests, decided_returns) * 100.0

    avg_days_to_refund = float(completed_refunds_df["Days_To_Refund"].mean())
    avg_days_to_return = float(fact["Days_To_Return"].mean())
    return_value_pct = safe_div(total_refund_amount, total_sales_value) * 100.0

    # Monthly growth
    fact["Year_Month"] = pd.to_datetime(fact["Return_Date"]).dt.to_period("M").astype(str)
    monthly = fact.groupby("Year_Month")["Return_ID"].count().sort_index()
    mom_growth = monthly.pct_change() * 100.0
    latest_mom_growth_pct = float(mom_growth.iloc[-1]) if len(mom_growth) > 1 else 0.0

    # Category-wise return rate
    ord_prod = dim_order.merge(
        dim_product[["Product_ID", "Product_Category"]],
        left_on="Primary_Product_ID",
        right_on="Product_ID",
        how="left",
    )
    sold_by_cat = ord_prod.groupby("Product_Category")["Total_Units"].sum()
    ret_by_cat = fact.groupby("Product_Category")["Quantity"].sum()
    cat_return_rates = {
        cat: round(safe_div(ret_by_cat.get(cat, 0), sold_by_cat.get(cat, 0)) * 100.0, 2)
        for cat in sold_by_cat.index
    }

    # Top operational insights
    top_reason = fact["Return_Reason"].value_counts().idxmax()
    top_reason_share = safe_div(fact["Return_Reason"].value_counts().max(), total_return_requests) * 100.0
    top_region = fact["Region"].value_counts().idxmax()
    top_cat_volume = fact["Product_Category"].value_counts().idxmax()
    lowest_cat_rate = min(cat_return_rates, key=cat_return_rates.get)
    highest_cat_rate = max(cat_return_rates, key=cat_return_rates.get)

    return {
        "total_orders": total_orders,
        "total_products_sold": total_products_sold,
        "total_sales_value_inr": round(total_sales_value, 2),
        "total_return_requests": total_return_requests,
        "returned_units": returned_units,
        "return_rate_pct": round(return_rate_pct, 2),
        "total_refund_amount_inr": round(total_refund_amount, 2),
        "avg_refund_amount_inr": round(avg_refund_amount, 2),
        "completed_refund_count": completed_refund_count,
        "approved_return_count": approved_refund_requests,
        "refund_completion_rate_pct": round(refund_completion_rate_pct, 2),
        "return_approval_rate_pct": round(return_approval_rate_pct, 2),
        "avg_days_to_refund": round(avg_days_to_refund, 2),
        "avg_days_to_return": round(avg_days_to_return, 2),
        "return_value_pct": round(return_value_pct, 2),
        "latest_monthly_return_growth_pct": round(latest_mom_growth_pct, 2),
        "category_return_rates_pct": cat_return_rates,
        "highest_return_volume_category": top_cat_volume,
        "highest_return_rate_category": highest_cat_rate,
        "lowest_return_rate_category": lowest_cat_rate,
        "top_return_reason": top_reason,
        "top_return_reason_share_pct": round(top_reason_share, 2),
        "top_return_region": top_region,
    }


def generate_charts(fact: pd.DataFrame, dim_order: pd.DataFrame, dim_product: pd.DataFrame, kpis: dict):
    fact = fact.copy()
    fact["Year_Month"] = pd.to_datetime(fact["Return_Date"]).dt.to_period("M").astype(str)

    # 1. Monthly return trend
    monthly = (
        fact.groupby("Year_Month")
        .agg(
            Return_Requests=("Return_ID", "count"),
            Refund_INR=("Refund_Amount", lambda s: s[fact.loc[s.index, "Refund_Status"] == "Completed"].sum()),
        )
        .reset_index()
        .sort_values("Year_Month")
    )
    fig, ax1 = plt.subplots(figsize=(11, 5))
    ax1.plot(monthly["Year_Month"], monthly["Return_Requests"], color=BLUE, marker="o", linewidth=2.2, label="Return Requests")
    ax1.set_title("Monthly Return Requests & Completed Refund Exposure (2024–2025)", fontsize=13, fontweight="bold", pad=12)
    ax1.set_xlabel("Month")
    ax1.set_ylabel("Return Requests", color=BLUE)
    ax1.tick_params(axis="x", rotation=45)
    ax2 = ax1.twinx()
    ax2.bar(monthly["Year_Month"], monthly["Refund_INR"], alpha=0.22, color=TEAL, label="Completed Refund (INR)")
    ax2.set_ylabel("Completed Refund (INR)", color=TEAL)
    ax2.yaxis.set_major_formatter(mtick.FuncFormatter(format_inr_short))
    ax2.spines["top"].set_visible(False)
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", frameon=True)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "01_monthly_return_trend.png", dpi=150)
    plt.close()

    # 2. Return volume by category
    cat_vol = fact["Product_Category"].value_counts().sort_values()
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(cat_vol.index, cat_vol.values, color=BLUE)
    ax.set_title("Total Return Requests by Product Category", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Number of Return Requests")
    ax.set_ylabel("Product Category")
    for b in bars:
        ax.text(b.get_width() + 40, b.get_y() + b.get_height() / 2, f"{int(b.get_width()):,}", va="center", fontsize=9)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "02_return_volume_by_category.png", dpi=150)
    plt.close()

    # 3. Return rate by category
    rates_s = pd.Series(kpis["category_return_rates_pct"]).sort_values()
    fig, ax = plt.subplots(figsize=(9, 5))
    colors = [RED if v > 30 else BLUE for v in rates_s.values]
    bars = ax.barh(rates_s.index, rates_s.values, color=colors)
    ax.set_title("Unit Return Rate (%) by Product Category", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Return Rate (%)")
    ax.set_ylabel("Product Category")
    for b in bars:
        ax.text(b.get_width() + 0.5, b.get_y() + b.get_height() / 2, f"{b.get_width():.1f}%", va="center", fontsize=9)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "03_return_rate_by_category.png", dpi=150)
    plt.close()

    # 4. Refund amount by category
    cat_ref = (
        fact[fact["Refund_Status"] == "Completed"]
        .groupby("Product_Category")["Refund_Amount"]
        .sum()
        .sort_values()
    )
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(cat_ref.index, cat_ref.values, color=TEAL)
    ax.set_title("Completed Refund Exposure (INR) by Product Category", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Total Completed Refund (INR)")
    ax.set_ylabel("Product Category")
    ax.xaxis.set_major_formatter(mtick.FuncFormatter(format_inr_short))
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "04_refund_amount_by_category.png", dpi=150)
    plt.close()

    # 5. Return reason distribution
    rsn_cnt = fact["Return_Reason"].value_counts().sort_values()
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(rsn_cnt.index, rsn_cnt.values, color=NAVY)
    ax.set_title("Return Reason Distribution", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Return Requests")
    ax.set_ylabel("Return Reason")
    for b in bars:
        ax.text(b.get_width() + 30, b.get_y() + b.get_height() / 2, f"{int(b.get_width()):,}", va="center", fontsize=9)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "05_return_reason_distribution.png", dpi=150)
    plt.close()

    # 6. Refund processing time distribution
    comp = fact[fact["Refund_Status"] == "Completed"]
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.histplot(comp["Days_To_Refund"].dropna(), bins=20, kde=True, color=BLUE, ax=ax)
    mean_d = comp["Days_To_Refund"].mean()
    ax.axvline(mean_d, color=RED, linestyle="--", linewidth=1.8, label=f"Mean: {mean_d:.1f} days")
    ax.set_title("Refund Processing Time Distribution (Completed Refunds)", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Days to Refund")
    ax.set_ylabel("Count of Refunds")
    ax.legend()
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "06_refund_processing_time_dist.png", dpi=150)
    plt.close()

    # 7. Top and bottom 10 products
    prod_counts = (
        fact.merge(dim_product[["Product_ID", "Product_Name"]], on="Product_ID", how="left")
        .groupby("Product_Name")["Return_ID"]
        .count()
        .sort_values(ascending=False)
    )
    top5 = prod_counts.head(5)
    bot5 = prod_counts.tail(5)
    comb = pd.concat([top5, bot5]).sort_values()
    fig, ax = plt.subplots(figsize=(10, 5.5))
    colors = [RED if v >= top5.min() else TEAL for v in comb.values]
    ax.barh(comb.index, comb.values, color=colors)
    ax.set_title("Top 5 Highest-Return vs Bottom 5 Lowest-Return Products", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Return Requests")
    ax.set_ylabel("Product Name")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "07_top_bottom_products.png", dpi=150)
    plt.close()

    # 8. Regional return heatmap
    piv = fact.pivot_table(index="Product_Category", columns="Region", values="Return_ID", aggfunc="count", fill_value=0)
    fig, ax = plt.subplots(figsize=(8.5, 5.5))
    sns.heatmap(piv, annot=True, fmt="d", cmap="Blues", linewidths=0.5, ax=ax)
    ax.set_title("Return Volume Heatmap: Product Category vs. Region", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Region")
    ax.set_ylabel("Product Category")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "08_regional_return_heatmap.png", dpi=150)
    plt.close()

    # 9. Sales channel comparison
    ch = (
        fact.groupby("Sales_Channel")
        .agg(Returns=("Return_ID", "count"), Avg_Days=("Days_To_Refund", "mean"))
        .reset_index()
    )
    fig, ax1 = plt.subplots(figsize=(8.5, 5))
    x = np.arange(len(ch))
    w = 0.36
    ax1.bar(x - w / 2, ch["Returns"], width=w, color=BLUE, label="Return Volume")
    ax1.set_ylabel("Return Requests", color=BLUE)
    ax1.set_xticks(x)
    ax1.set_xticklabels(ch["Sales_Channel"])
    ax2 = ax1.twinx()
    ax2.bar(x + w / 2, ch["Avg_Days"], width=w, color=AMBER, label="Avg Days to Refund")
    ax2.set_ylabel("Avg Days to Refund", color=AMBER)
    ax2.spines["top"].set_visible(False)
    ax1.set_title("Sales Channel Comparison: Return Volume vs. Refund Turnaround", fontsize=13, fontweight="bold", pad=12)
    l1, lb1 = ax1.get_legend_handles_labels()
    l2, lb2 = ax2.get_legend_handles_labels()
    ax1.legend(l1 + l2, lb1 + lb2, loc="upper right")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "09_sales_channel_comparison.png", dpi=150)
    plt.close()

    # 10. Customer segment comparison
    seg = (
        fact[fact["Refund_Status"] == "Completed"]
        .groupby("Customer_Segment")
        .agg(Completed_Refunds=("Return_ID", "count"), Avg_Refund=("Refund_Amount", "mean"))
        .reset_index()
    )
    fig, ax = plt.subplots(figsize=(8.5, 5))
    sns.barplot(data=seg, x="Customer_Segment", y="Avg_Refund", palette=[BLUE, TEAL, AMBER, NAVY], ax=ax, hue="Customer_Segment", legend=False)
    ax.set_title("Average Completed Refund Amount (INR) by Customer Segment", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Customer Segment")
    ax.set_ylabel("Average Refund Amount (INR)")
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(format_inr_short))
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "10_customer_segment_comparison.png", dpi=150)
    plt.close()


def run_baseline_model(fact: pd.DataFrame) -> dict:
    """
    Exploratory baseline Logistic Regression to inspect feature associations
    with Return_Status == 'Rejected' on synthetic data.
    Not for real-world prediction or individual decision-making.
    """
    decided = fact[fact["Return_Status"].isin(["Approved", "Completed", "Rejected"])].copy()
    decided["Is_Rejected"] = (decided["Return_Status"] == "Rejected").astype(int)

    features = ["Product_Category", "Return_Reason", "Product_Condition", "Sales_Channel", "Region", "Days_To_Return"]
    X = decided[features]
    y = decided["Is_Rejected"]

    cat_cols = ["Product_Category", "Return_Reason", "Product_Condition", "Sales_Channel", "Region"]
    pre = ColumnTransformer(
        transformers=[("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols)],
        remainder="passthrough",
    )
    clf = Pipeline(
        steps=[
            ("pre", pre),
            ("lr", LogisticRegression(max_iter=500, class_weight="balanced", random_state=42)),
        ]
    )
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    clf.fit(X_train, y_train)
    preds = clf.predict(X_test)

    prec = precision_score(y_test, preds, zero_division=0)
    rec = recall_score(y_test, preds, zero_division=0)

    feat_names = clf.named_steps["pre"].get_feature_names_out()
    coefs = clf.named_steps["lr"].coef_[0]
    top_idx = np.argsort(np.abs(coefs))[-5:][::-1]
    top_features = [{"feature": str(feat_names[i]), "coef": round(float(coefs[i]), 3)} for i in top_idx]

    return {
        "note": "Exploratory synthetic pattern model (LogisticRegression, class_weight=balanced). Not for real-world prediction.",
        "rejection_precision": round(float(prec), 3),
        "rejection_recall": round(float(rec), 3),
        "top_associated_features": top_features,
    }


def main():
    fact = pd.read_csv(CLEAN_DIR / "fact_product_return.csv")
    dim_order = pd.read_csv(CLEAN_DIR / "dim_order.csv")
    dim_product = pd.read_csv(CLEAN_DIR / "dim_product.csv")

    kpis = compute_kpis(fact, dim_order, dim_product)
    kpis["exploratory_baseline_model"] = run_baseline_model(fact)

    with open(REPORTS_DIR / "kpis.json", "w", encoding="utf-8") as f:
        json.dump(kpis, f, indent=2)

    generate_charts(fact, dim_order, dim_product, kpis)
    print("KPI calculation complete. Saved reports/kpis.json and 10 charts in reports/charts/.")
    print(f"Total Orders: {kpis['total_orders']:,} | Return Requests: {kpis['total_return_requests']:,} | Return Rate: {kpis['return_rate_pct']}%")
    print(f"Total Completed Refund: INR {kpis['total_refund_amount_inr']:,.2f} | Avg Days to Refund: {kpis['avg_days_to_refund']}")


if __name__ == "__main__":
    main()
