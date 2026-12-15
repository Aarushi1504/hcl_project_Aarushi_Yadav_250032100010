"""
generate_data.py
Generates 7 interconnected synthetic CSV datasets for ShopSphere's
Product Return and Refund Analysis project in data/raw/, with
controlled data-quality issues injected and logged to
reports/injected_issues_manifest.csv.

Seed: 42 (fully reproducible)
"""

from pathlib import Path
import numpy as np
import pandas as pd

SEED = 42
rng = np.random.default_rng(SEED)

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
REPORTS_DIR = BASE_DIR / "reports"
RAW_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)


def build_dim_region() -> pd.DataFrame:
    regions_data = [
        ("REG-01", "North", "Delhi", "Metro", "DEL-HUB"),
        ("REG-02", "North", "Uttar Pradesh", "Tier-1", "LKO-HUB"),
        ("REG-03", "North", "Haryana", "Tier-2", "DEL-HUB"),
        ("REG-04", "North", "Punjab", "Tier-3", "DEL-HUB"),
        ("REG-05", "South", "Karnataka", "Metro", "BLR-HUB"),
        ("REG-06", "South", "Tamil Nadu", "Metro", "MAA-HUB"),
        ("REG-07", "South", "Telangana", "Tier-1", "HYD-HUB"),
        ("REG-08", "South", "Kerala", "Tier-2", "BLR-HUB"),
        ("REG-09", "West", "Maharashtra", "Metro", "BOM-HUB"),
        ("REG-10", "West", "Gujarat", "Tier-1", "AMD-HUB"),
        ("REG-11", "West", "Rajasthan", "Tier-2", "BOM-HUB"),
        ("REG-12", "West", "Goa", "Tier-3", "BOM-HUB"),
        ("REG-13", "East", "West Bengal", "Metro", "CCU-HUB"),
        ("REG-14", "East", "Odisha", "Tier-2", "CCU-HUB"),
        ("REG-15", "East", "Bihar", "Tier-3", "CCU-HUB"),
        ("REG-16", "East", "Assam", "Tier-3", "CCU-HUB"),
    ]
    return pd.DataFrame(
        regions_data,
        columns=["Region_ID", "Region", "State", "City_Tier", "Logistics_Hub"],
    )


def build_dim_date() -> pd.DataFrame:
    dates = pd.date_range("2024-01-01", "2025-12-31", freq="D")
    festival_map = {
        1: "Republic Day Sale",
        7: "Independence Sale",
        10: "Diwali Sale",
        11: "Diwali Sale",
        12: "End of Season Sale",
    }
    df = pd.DataFrame({"Full_Date": dates})
    df["Date_Key"] = df["Full_Date"].dt.strftime("%Y%m%d").astype(int)
    df["Year"] = df["Full_Date"].dt.year
    df["Quarter"] = "Q" + df["Full_Date"].dt.quarter.astype(str)
    df["Month_Number"] = df["Full_Date"].dt.month
    df["Month_Name"] = df["Full_Date"].dt.strftime("%b")
    df["Year_Month"] = df["Full_Date"].dt.strftime("%Y-%m")
    df["Day_Of_Week"] = df["Full_Date"].dt.day_name()
    df["Is_Weekend"] = np.where(df["Full_Date"].dt.dayofweek >= 5, "Yes", "No")
    df["Festival_Season"] = df["Month_Number"].map(festival_map).fillna("Regular")
    df["Full_Date"] = df["Full_Date"].dt.strftime("%Y-%m-%d")
    return df[
        [
            "Date_Key",
            "Full_Date",
            "Year",
            "Quarter",
            "Month_Number",
            "Month_Name",
            "Year_Month",
            "Day_Of_Week",
            "Is_Weekend",
            "Festival_Season",
        ]
    ]


def build_dim_return_reason() -> pd.DataFrame:
    reasons = [
        ("RSN-01", "Defective Product", "Quality", "Yes"),
        ("RSN-02", "Damaged During Delivery", "Logistics", "Yes"),
        ("RSN-03", "Wrong Product Delivered", "Logistics", "Yes"),
        ("RSN-04", "Size or Fit Issue", "Sizing & Fit", "Yes"),
        ("RSN-05", "Product Not as Expected", "Expectation", "Yes"),
        ("RSN-06", "Changed Mind", "Buyer Remorse", "No"),
        ("RSN-07", "Late Delivery", "Logistics", "Yes"),
        ("RSN-08", "Missing Components", "Quality", "Yes"),
    ]
    return pd.DataFrame(
        reasons,
        columns=["Reason_ID", "Return_Reason", "Reason_Category", "Is_Controllable"],
    )


def build_dim_product() -> pd.DataFrame:
    catalog_spec = {
        "Electronics": {
            "Smartphones": (12000, 55000, 12, "Yes"),
            "Audio & Headphones": (1200, 9500, 12, "Yes"),
            "Laptops & Tablets": (24000, 85000, 24, "Yes"),
            "Smartwatches": (2500, 18000, 12, "Yes"),
        },
        "Fashion": {
            "Men Apparel": (699, 3499, 0, "No"),
            "Women Apparel": (799, 4499, 0, "No"),
            "Footwear": (999, 4999, 6, "No"),
            "Ethnic Wear": (1499, 6999, 0, "No"),
        },
        "Home Appliances": {
            "Kitchen Appliances": (1800, 14500, 12, "Yes"),
            "Air & Cooling": (3200, 32000, 24, "Yes"),
            "Cleaning Devices": (2500, 18500, 12, "Yes"),
        },
        "Beauty & Personal Care": {
            "Skincare": (349, 2499, 0, "Yes"),
            "Cosmetics": (399, 2999, 0, "Yes"),
            "Grooming Devices": (999, 4999, 12, "No"),
        },
        "Accessories": {
            "Watches & Bags": (899, 6500, 12, "No"),
            "Eyewear": (699, 3999, 6, "Yes"),
            "Mobile Accessories": (299, 1999, 6, "No"),
        },
        "Home & Living": {
            "Bedding & Decor": (599, 3999, 0, "No"),
            "Lighting": (499, 3499, 12, "Yes"),
            "Storage & Organizers": (449, 2499, 0, "No"),
        },
    }

    suppliers_by_cat = {
        "Electronics": ["Apex ElectroTech", "Astra Devices", "Zenith Tech Supply"],
        "Fashion": ["Vastra Creations", "Kaveri Textiles", "UrbanTrend India"],
        "Home Appliances": ["Nova Homeware", "Apex ElectroTech", "PrimeSource Retail"],
        "Beauty & Personal Care": ["GlowCraft Labs", "Pristine Care"],
        "Accessories": ["Metro Accessories", "UrbanTrend India", "PrimeSource Retail"],
        "Home & Living": ["Aura Living", "Nova Homeware"],
    }

    rows = []
    idx = 1
    for cat, subcats in catalog_spec.items():
        for subcat, (p_min, p_max, warranty, fragile) in subcats.items():
            # 12 products per subcategory -> 240 products
            for n in range(1, 13):
                pid = f"PRD-{idx:04d}"
                price = int(np.round(rng.uniform(p_min, p_max) / 10) * 10)
                supplier = rng.choice(suppliers_by_cat[cat])
                pname = f"{subcat} Model {n:02d}"
                rows.append(
                    (
                        pid,
                        pname,
                        cat,
                        subcat,
                        price,
                        supplier,
                        warranty,
                        fragile,
                    )
                )
                idx += 1

    return pd.DataFrame(
        rows,
        columns=[
            "Product_ID",
            "Product_Name",
            "Product_Category",
            "Product_Subcategory",
            "Product_Price",
            "Supplier",
            "Warranty_Months",
            "Is_Fragile",
        ],
    )


def build_dim_customer(dim_region: pd.DataFrame, n_customers: int = 12000) -> pd.DataFrame:
    cids = [f"CUST-{i:05d}" for i in range(1, n_customers + 1)]
    segments = rng.choice(
        ["Regular", "Premium", "New", "VIP"],
        size=n_customers,
        p=[0.48, 0.22, 0.20, 0.10],
    )
    reg_indices = rng.integers(0, len(dim_region), size=n_customers)
    reg_ids = dim_region["Region_ID"].values[reg_indices]
    reg_names = dim_region["Region"].values[reg_indices]
    tenure = np.where(
        segments == "New",
        rng.integers(1, 6, size=n_customers),
        np.where(
            segments == "VIP",
            rng.integers(18, 72, size=n_customers),
            rng.integers(4, 48, size=n_customers),
        ),
    )
    pref_channel = rng.choice(
        ["Mobile App", "Web Portal", "Marketplace Partner"],
        size=n_customers,
        p=[0.54, 0.28, 0.18],
    )
    return pd.DataFrame(
        {
            "Customer_ID": cids,
            "Customer_Segment": segments,
            "Region_ID": reg_ids,
            "Region": reg_names,
            "Account_Tenure_Months": tenure,
            "Preferred_Channel": pref_channel,
        }
    )


def build_dim_order(
    dim_customer: pd.DataFrame,
    dim_product: pd.DataFrame,
    dim_date: pd.DataFrame,
    n_orders: int = 62000,
) -> pd.DataFrame:
    # Seasonal month weights (Oct-Nov Diwali peak, Dec End-of-Season, Jul Sale)
    month_weights = {
        1: 1.05, 2: 0.85, 3: 0.90, 4: 0.92, 5: 0.95, 6: 0.95,
        7: 1.12, 8: 0.92, 9: 1.00, 10: 1.32, 11: 1.28, 12: 1.18,
    }
    date_probs = dim_date["Month_Number"].map(month_weights).values
    date_probs = date_probs / date_probs.sum()

    chosen_date_idx = rng.choice(len(dim_date), size=n_orders, p=date_probs)
    chosen_cust_idx = rng.integers(0, len(dim_customer), size=n_orders)
    chosen_prod_idx = rng.integers(0, len(dim_product), size=n_orders)

    total_units = rng.choice([1, 2, 3, 4], size=n_orders, p=[0.68, 0.21, 0.08, 0.03])
    unit_prices = dim_product["Product_Price"].values[chosen_prod_idx]
    order_values = (unit_prices * total_units).astype(float)

    channels = rng.choice(
        ["Mobile App", "Web Portal", "Marketplace Partner"],
        size=n_orders,
        p=[0.52, 0.28, 0.20],
    )
    payments = rng.choice(
        ["UPI", "Credit Card", "Debit Card", "Cash on Delivery", "Net Banking"],
        size=n_orders,
        p=[0.42, 0.22, 0.14, 0.15, 0.07],
    )

    df_orders = pd.DataFrame(
        {
            "Order_ID": [f"ORD-{i:06d}" for i in range(1, n_orders + 1)],
            "Customer_ID": dim_customer["Customer_ID"].values[chosen_cust_idx],
            "Region_ID": dim_customer["Region_ID"].values[chosen_cust_idx],
            "Region": dim_customer["Region"].values[chosen_cust_idx],
            "Primary_Product_ID": dim_product["Product_ID"].values[chosen_prod_idx],
            "Purchase_Date": dim_date["Full_Date"].values[chosen_date_idx],
            "Date_Key": dim_date["Date_Key"].values[chosen_date_idx],
            "Sales_Channel": channels,
            "Payment_Method": payments,
            "Total_Units": total_units,
            "Order_Value": order_values,
        }
    )
    return df_orders


def build_fact_returns(
    dim_order: pd.DataFrame,
    dim_product: pd.DataFrame,
    dim_customer: pd.DataFrame,
    dim_return_reason: pd.DataFrame,
) -> pd.DataFrame:
    # Category-level base return probabilities
    cat_return_prob = {
        "Fashion": 0.36,
        "Electronics": 0.24,
        "Home Appliances": 0.21,
        "Accessories": 0.19,
        "Home & Living": 0.15,
        "Beauty & Personal Care": 0.12,
    }
    # Supplier risk multipliers (2 suppliers have elevated defect rates)
    supplier_mult = {
        "Zenith Tech Supply": 1.35,
        "UrbanTrend India": 1.30,
        "PrimeSource Retail": 1.15,
    }

    prod_lookup = dim_product.set_index("Product_ID")
    cust_lookup = dim_customer.set_index("Customer_ID")
    reason_lookup = dim_return_reason.set_index("Return_Reason")

    merged = dim_order.merge(
        dim_product[
            [
                "Product_ID",
                "Product_Category",
                "Product_Subcategory",
                "Product_Price",
                "Supplier",
            ]
        ],
        left_on="Primary_Product_ID",
        right_on="Product_ID",
        how="left",
    ).merge(
        dim_customer[["Customer_ID", "Customer_Segment"]],
        on="Customer_ID",
        how="left",
    )

    # Calculate return probability per order
    base_p = merged["Product_Category"].map(cat_return_prob).values
    sup_p = merged["Supplier"].map(supplier_mult).fillna(1.0).values
    chan_p = np.where(merged["Sales_Channel"] == "Marketplace Partner", 1.18, 1.0)
    reg_p = np.where(merged["Region"].isin(["North", "East"]), 1.08, 0.95)
    # Festive spike in Oct/Nov
    purchase_dt = pd.to_datetime(merged["Purchase_Date"])
    fest_p = np.where(purchase_dt.dt.month.isin([10, 11]), 1.15, 1.0)

    final_p = np.clip(base_p * sup_p * chan_p * reg_p * fest_p * 1.15, 0.05, 0.70)
    is_returned = rng.random(len(merged)) < final_p

    ret_orders = merged[is_returned].copy().reset_index(drop=True)
    # Cap or target ~17,500 records
    if len(ret_orders) > 18000:
        ret_orders = ret_orders.sample(n=17500, random_state=SEED).reset_index(drop=True)

    n_ret = len(ret_orders)

    # Assign Return Reason conditioned on Product Category
    reason_choices = {
        "Fashion": (
            ["Size or Fit Issue", "Product Not as Expected", "Changed Mind", "Defective Product", "Wrong Product Delivered", "Late Delivery"],
            [0.42, 0.24, 0.16, 0.08, 0.06, 0.04],
        ),
        "Electronics": (
            ["Defective Product", "Damaged During Delivery", "Missing Components", "Product Not as Expected", "Wrong Product Delivered", "Changed Mind"],
            [0.34, 0.22, 0.16, 0.12, 0.08, 0.08],
        ),
        "Home Appliances": (
            ["Damaged During Delivery", "Defective Product", "Missing Components", "Late Delivery", "Product Not as Expected", "Changed Mind"],
            [0.30, 0.30, 0.15, 0.10, 0.09, 0.06],
        ),
        "Beauty & Personal Care": (
            ["Damaged During Delivery", "Product Not as Expected", "Wrong Product Delivered", "Changed Mind", "Late Delivery"],
            [0.28, 0.28, 0.18, 0.16, 0.10],
        ),
        "Accessories": (
            ["Product Not as Expected", "Size or Fit Issue", "Defective Product", "Changed Mind", "Damaged During Delivery"],
            [0.30, 0.22, 0.18, 0.18, 0.12],
        ),
        "Home & Living": (
            ["Damaged During Delivery", "Product Not as Expected", "Changed Mind", "Missing Components", "Late Delivery"],
            [0.32, 0.26, 0.18, 0.14, 0.10],
        ),
    }

    reasons = []
    for cat in ret_orders["Product_Category"].values:
        opts, probs = reason_choices[cat]
        reasons.append(rng.choice(opts, p=probs))
    ret_orders["Return_Reason"] = reasons
    ret_orders["Reason_ID"] = ret_orders["Return_Reason"].map(reason_lookup["Reason_ID"])

    # Returned quantity <= Total_Units
    ret_qty = np.array(
        [rng.integers(1, u + 1) if u > 1 else 1 for u in ret_orders["Total_Units"].values]
    )
    ret_orders["Quantity"] = ret_qty

    # Days to Return (1 to 30 days, longer for Fashion/Changed Mind, shorter for Defective/Damaged)
    days_to_ret = rng.integers(2, 22, size=n_ret)
    days_to_ret = np.where(
        ret_orders["Return_Reason"].isin(["Damaged During Delivery", "Wrong Product Delivered"]),
        rng.integers(1, 8, size=n_ret),
        days_to_ret,
    )
    ret_orders["Days_To_Return"] = days_to_ret
    ret_dt = pd.to_datetime(ret_orders["Purchase_Date"]) + pd.to_timedelta(days_to_ret, unit="D")
    # Keep within 2025-12-31 for clean calendar alignment
    ret_dt = ret_dt.clip(upper=pd.Timestamp("2025-12-31"))
    ret_orders["Days_To_Return"] = (ret_dt - pd.to_datetime(ret_orders["Purchase_Date"])).dt.days
    ret_orders["Return_Date"] = ret_dt.dt.strftime("%Y-%m-%d")

    # Product Condition conditioned on Return_Reason
    conditions = []
    for rsn in ret_orders["Return_Reason"].values:
        if rsn in ["Damaged During Delivery"]:
            conditions.append(rng.choice(["Damaged", "Opened - Good", "Missing Parts"], p=[0.75, 0.15, 0.10]))
        elif rsn in ["Missing Components"]:
            conditions.append(rng.choice(["Missing Parts", "Opened - Good"], p=[0.80, 0.20]))
        elif rsn in ["Changed Mind", "Late Delivery"]:
            conditions.append(rng.choice(["Unopened", "Like New", "Opened - Good"], p=[0.55, 0.30, 0.15]))
        else:
            conditions.append(rng.choice(["Like New", "Opened - Good", "Damaged", "Unopened"], p=[0.35, 0.35, 0.18, 0.12]))
    ret_orders["Product_Condition"] = conditions

    # Return Status & Refund Status realistic state machine
    ret_statuses = []
    ref_statuses = []
    for cond, rsn in zip(ret_orders["Product_Condition"].values, ret_orders["Return_Reason"].values):
        if cond == "Damaged" and rsn in ["Changed Mind", "Size or Fit Issue"]:
            rs = rng.choice(["Rejected", "Pending", "Approved"], p=[0.70, 0.15, 0.15])
        else:
            rs = rng.choice(
                ["Completed", "Approved", "Pending", "Requested", "Rejected", "Cancelled"],
                p=[0.56, 0.16, 0.09, 0.06, 0.08, 0.05],
            )
        ret_statuses.append(rs)

        if rs == "Completed":
            ref_statuses.append(rng.choice(["Completed", "Processing"], p=[0.90, 0.10]))
        elif rs == "Approved":
            ref_statuses.append(rng.choice(["Processing", "Completed", "Pending"], p=[0.50, 0.30, 0.20]))
        elif rs in ["Pending", "Requested"]:
            ref_statuses.append("Pending")
        elif rs == "Rejected":
            ref_statuses.append("Rejected")
        else:  # Cancelled
            ref_statuses.append("Not Applicable")

    ret_orders["Return_Status"] = ret_statuses
    ret_orders["Refund_Status"] = ref_statuses

    # Days to Refund (only populated when Refund_Status == Completed; otherwise NaN legitimately)
    base_refund_days = rng.integers(2, 11, size=n_ret).astype(float)
    base_refund_days += np.where(ret_orders["Sales_Channel"] == "Marketplace Partner", 3.0, 0.0)
    base_refund_days -= np.where(ret_orders["Customer_Segment"].isin(["VIP", "Premium"]), 1.5, 0.0)
    base_refund_days += np.where(ret_orders["Product_Condition"].isin(["Damaged", "Missing Parts"]), 2.5, 0.0)
    base_refund_days = np.clip(np.round(base_refund_days), 1, 25)

    ret_orders["Days_To_Refund"] = np.where(
        ret_orders["Refund_Status"] == "Completed", base_refund_days, np.nan
    )

    # Refund Amount: item price * returned qty (0 for Rejected/Cancelled)
    raw_refund = ret_orders["Product_Price"] * ret_orders["Quantity"]
    ret_orders["Refund_Amount"] = np.where(
        ret_orders["Refund_Status"].isin(["Rejected", "Not Applicable"]),
        0.0,
        raw_refund.astype(float),
    )

    ret_orders["Is_Expedited_Refund"] = np.where(
        ret_orders["Customer_Segment"].isin(["VIP", "Premium"]), "Yes", "No"
    )

    ret_orders["Return_ID"] = [f"RET-{i:06d}" for i in range(1, n_ret + 1)]

    fact_cols = [
        "Return_ID",
        "Order_ID",
        "Product_ID",
        "Customer_ID",
        "Region_ID",
        "Reason_ID",
        "Return_Date",
        "Purchase_Date",
        "Product_Category",
        "Product_Subcategory",
        "Product_Price",
        "Quantity",
        "Return_Reason",
        "Return_Status",
        "Refund_Status",
        "Refund_Amount",
        "Order_Value",
        "Sales_Channel",
        "Region",
        "Customer_Segment",
        "Product_Condition",
        "Supplier",
        "Days_To_Return",
        "Days_To_Refund",
        "Is_Expedited_Refund",
    ]
    return ret_orders[fact_cols]


def inject_quality_issues(fact: pd.DataFrame):
    """Inject 10 controlled data-quality issues and log them to manifest."""
    df = fact.copy()
    manifest = []

    def log_issue(issue_type, column, count, description, expected_rule):
        manifest.append(
            {
                "Issue_Type": issue_type,
                "Target_Table": "fact_product_return.csv",
                "Affected_Column": column,
                "Injected_Count": count,
                "Description": description,
                "Expected_Cleaning_Rule": expected_rule,
            }
        )

    n = len(df)

    # 1. Duplicate records (120 exact duplicates)
    dup_idx = rng.choice(n, size=120, replace=False)
    df = pd.concat([df, df.iloc[dup_idx]], ignore_index=True)
    log_issue(
        "Duplicate Records",
        "Return_ID",
        120,
        "Exact duplicate return rows appended.",
        "Drop exact duplicate Return_ID rows keeping first occurrence.",
    )

    # 2. Missing values (non-legitimate nulls)
    miss_cond_idx = rng.choice(n, size=180, replace=False)
    df.loc[miss_cond_idx, "Product_Condition"] = np.nan
    miss_sup_idx = rng.choice(n, size=90, replace=False)
    df.loc[miss_sup_idx, "Supplier"] = np.nan
    miss_seg_idx = rng.choice(n, size=100, replace=False)
    df.loc[miss_seg_idx, "Customer_Segment"] = np.nan
    comp_mask = df["Refund_Status"] == "Completed"
    comp_indices = df[comp_mask].index.values
    miss_ref_idx = rng.choice(comp_indices, size=min(80, len(comp_indices)), replace=False)
    df.loc[miss_ref_idx, "Refund_Amount"] = np.nan
    log_issue(
        "Missing Values",
        "Product_Condition, Supplier, Customer_Segment, Refund_Amount",
        len(miss_cond_idx) + len(miss_sup_idx) + len(miss_seg_idx) + len(miss_ref_idx),
        "Missing categorical attributes and missing Refund_Amount on completed refunds.",
        "Backfill Supplier/Customer_Segment from dimensions; impute Product_Condition='Not Inspected'; recompute Refund_Amount = Product_Price * Quantity.",
    )

    # 3. Inconsistent category labels
    cat_idx = rng.choice(n, size=240, replace=False)
    messy_map = {
        "Electronics": ["electronics", "ELECTRONICS", "  Electronics "],
        "Fashion": ["fashion", "FASHION", "Fashion "],
        "Home Appliances": ["home appliances", "Home appliance", "HOME APPLIANCES"],
        "Beauty & Personal Care": ["beauty & personal care", "Beauty & Personal care"],
        "Accessories": ["accessories", "ACCESSORIES"],
        "Home & Living": ["home & living", "Home and Living"],
    }
    for i in cat_idx:
        orig = df.loc[i, "Product_Category"]
        if orig in messy_map:
            df.loc[i, "Product_Category"] = rng.choice(messy_map[orig])
    log_issue(
        "Inconsistent Category Labels",
        "Product_Category",
        240,
        "Mixed casing, trailing spaces, and singular/alternate spellings.",
        "Strip whitespace, standardize casing, and map variants to canonical 6 categories.",
    )

    # 4. Invalid categorical values
    inv_cat_idx = rng.choice(n, size=70, replace=False)
    df.loc[inv_cat_idx[:35], "Return_Status"] = "UnknownStatus"
    df.loc[inv_cat_idx[35:], "Sales_Channel"] = "OfflineStore"
    log_issue(
        "Invalid Categorical Values",
        "Return_Status, Sales_Channel",
        70,
        "Unrecognized Return_Status ('UnknownStatus') and Sales_Channel ('OfflineStore').",
        "Exclude or map invalid Return_Status; backfill Sales_Channel from dim_order.",
    )

    # 5. Incorrect date formats
    date_idx = rng.choice(n, size=200, replace=False)
    for i in date_idx[:100]:
        dt = pd.to_datetime(df.loc[i, "Return_Date"])
        df.loc[i, "Return_Date"] = dt.strftime("%d/%m/%Y")
    for i in date_idx[100:]:
        dt = pd.to_datetime(df.loc[i, "Return_Date"])
        df.loc[i, "Return_Date"] = dt.strftime("%d-%b-%Y")
    log_issue(
        "Incorrect Date Formats",
        "Return_Date",
        200,
        "Mixed DD/MM/YYYY and DD-Mon-YYYY date strings instead of ISO YYYY-MM-DD.",
        "Parse mixed date formats safely and standardize to YYYY-MM-DD.",
    )

    # 6. Negative or impossible durations
    neg_dur_idx = rng.choice(n, size=110, replace=False)
    df.loc[neg_dur_idx[:60], "Days_To_Return"] = -rng.integers(1, 10, size=60)
    comp_idx2 = rng.choice(comp_indices, size=50, replace=False)
    df.loc[comp_idx2, "Days_To_Refund"] = -rng.integers(1, 7, size=50)
    log_issue(
        "Negative or Impossible Durations",
        "Days_To_Return, Days_To_Refund",
        110,
        "Negative turnaround days.",
        "Recompute Days_To_Return from Return_Date - Purchase_Date; set negative Days_To_Refund to median valid turnaround.",
    )

    # 7. Invalid numeric values
    inv_num_idx = rng.choice(n, size=75, replace=False)
    df.loc[inv_num_idx[:25], "Product_Price"] = -df.loc[inv_num_idx[:25], "Product_Price"]
    df.loc[inv_num_idx[25:50], "Refund_Amount"] = -500.0
    df.loc[inv_num_idx[50:], "Quantity"] = 0
    log_issue(
        "Invalid Numeric Values",
        "Product_Price, Refund_Amount, Quantity",
        75,
        "Negative prices/refunds and zero returned quantity.",
        "Restore Product_Price from dim_product; set Quantity=1 if 0; recompute Refund_Amount.",
    )

    # 8. Orphan foreign keys
    orphan_idx = rng.choice(n, size=60, replace=False)
    df.loc[orphan_idx[:20], "Product_ID"] = "PRD-9999"
    df.loc[orphan_idx[20:40], "Customer_ID"] = "CUST-99999"
    df.loc[orphan_idx[40:], "Order_ID"] = "ORD-999999"
    log_issue(
        "Orphan Foreign Keys",
        "Product_ID, Customer_ID, Order_ID",
        60,
        "Foreign keys referencing non-existent dimension/order records.",
        "Quarantine and exclude orphan FK rows to preserve referential integrity; log exclusions.",
    )

    # 9. Inconsistent flag encodings
    flag_idx = rng.choice(n, size=300, replace=False)
    variants = ["Y", "N", "1", "0", "yes", "no", "TRUE", "false"]
    df.loc[flag_idx, "Is_Expedited_Refund"] = rng.choice(variants, size=300)
    log_issue(
        "Inconsistent Flag Encodings",
        "Is_Expedited_Refund",
        300,
        "Mixed boolean representations (Y/N, 1/0, yes/no, TRUE/false).",
        "Standardize strictly to 'Yes' and 'No'.",
    )

    # 10. Extreme outliers
    out_idx = rng.choice(comp_indices, size=75, replace=False)
    df.loc[out_idx[:40], "Refund_Amount"] = df.loc[out_idx[:40], "Order_Value"] * 15.0
    df.loc[out_idx[40:], "Days_To_Refund"] = rng.choice([365.0, 999.0], size=35)
    log_issue(
        "Extreme Outliers",
        "Refund_Amount, Days_To_Refund",
        75,
        "Refund_Amount 15x Order_Value and Days_To_Refund >= 365.",
        "Cap Refund_Amount at Product_Price * Quantity; cap/impute extreme Days_To_Refund (>60) to category median.",
    )

    return df, pd.DataFrame(manifest)


def main():
    print("Generating ShopSphere datasets (seed=42)...")
    dim_region = build_dim_region()
    dim_date = build_dim_date()
    dim_reason = build_dim_return_reason()
    dim_product = build_dim_product()
    dim_customer = build_dim_customer(dim_region)
    dim_order = build_dim_order(dim_customer, dim_product, dim_date)
    fact_clean_base = build_fact_returns(dim_order, dim_product, dim_customer, dim_reason)

    fact_raw, manifest_df = inject_quality_issues(fact_clean_base)

    dim_region.to_csv(RAW_DIR / "dim_region.csv", index=False)
    dim_date.to_csv(RAW_DIR / "dim_date.csv", index=False)
    dim_reason.to_csv(RAW_DIR / "dim_return_reason.csv", index=False)
    dim_product.to_csv(RAW_DIR / "dim_product.csv", index=False)
    dim_customer.to_csv(RAW_DIR / "dim_customer.csv", index=False)
    dim_order.to_csv(RAW_DIR / "dim_order.csv", index=False)
    fact_raw.to_csv(RAW_DIR / "fact_product_return.csv", index=False)
    manifest_df.to_csv(REPORTS_DIR / "injected_issues_manifest.csv", index=False)

    print(f"dim_region: {len(dim_region):,} rows")
    print(f"dim_date: {len(dim_date):,} rows")
    print(f"dim_return_reason: {len(dim_reason):,} rows")
    print(f"dim_product: {len(dim_product):,} rows")
    print(f"dim_customer: {len(dim_customer):,} rows")
    print(f"dim_order: {len(dim_order):,} rows")
    print(f"fact_product_return (raw): {len(fact_raw):,} rows")
    print(f"Injected issue types logged: {len(manifest_df)}")


if __name__ == "__main__":
    main()
