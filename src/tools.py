# src/tools.py

import pandas as pd


# Load CSV -------------------------------------------------------
def load_and_prepare():
    df = pd.read_csv("data/sme_finance.csv")
    return df


# Normalize month formats (user → CSV formats like May-23) --------
def normalize_month(text: str):
    text = text.lower().replace(" ", "").replace("2023", "23")

    month_map = {
        "jan": "jan-23",
        "feb": "feb-23",
        "mar": "mar-23",
        "apr": "apr-23",
        "may": "may-23",
        "jun": "jun-23",
        "jul": "jul-23",
        "aug": "aug-23",
        "sep": "sep-23",
        "oct": "oct-23",
    }

    for m in month_map:
        if m in text:
            return month_map[m]

    return None


# Compute Profit ---------------------------------------------------
def compute_profit(month_query: str):
    df = load_and_prepare()

    # Normalize input → CSV format
    key = normalize_month(month_query)
    if key is None:
        return None

    # Match month in CSV
    row = df[df["Month"].str.lower() == key]
    if row.empty:
        return None

    row = row.iloc[0]  # Correct row selection

    sales = int(row["Sales (INR)"])
    expenses = int(row["Expenses (INR)"])
    profit = sales - expenses

    return {
        "month": row["Month"],
        "sales": sales,
        "expenses": expenses,
        "profit": profit,
    }


# Recommendation Logic ---------------------------------------------
def recommend_actions(month_query: str):
    df = load_and_prepare()

    key = normalize_month(month_query)
    if key is None:
        return None

    row = df[df["Month"].str.lower() == key]
    if row.empty:
        return None

    row = row.iloc[0]

    output = []

    # Inventory cost analysis (highest)
    inventory_cost = row["Inventory Cost (INR)"]
    max_inventory = df["Inventory Cost (INR)"].max()

    if inventory_cost == max_inventory:
        output.append(
            f"1. Reduce inventory holding costs (₹{inventory_cost:,} is highest in last 6 months)."
        )

    # Marketing spend analysis (lowest)
    marketing_spend = row["Marketing Spend (INR)"]
    min_marketing = df["Marketing Spend (INR)"].min()

    if marketing_spend == min_marketing:
        output.append(
            f"2. Increase marketing spend (June spend ₹{marketing_spend:,} was lowest) to regain customers."
        )

    # If nothing matched
    if not output:
        output.append("Performance looks stable.")

    return output
