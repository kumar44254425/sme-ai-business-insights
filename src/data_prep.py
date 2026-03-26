# src/data_prep.py
import pandas as pd
from typing import Tuple, List, Dict

def load_and_prepare(path: str = "data/sme_finance.csv") -> Tuple[List[Dict], pd.DataFrame]:
    """
    Load CSV and return list of records and the DataFrame.
    Each record has id, month, numeric fields, and a text string for embedding.
    """
    df = pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]

    records = []
    for _, r in df.iterrows():
        month = str(r['Month']).strip()
        text = (
            f"Month: {month}. Sales: ₹{int(r['Sales (INR)'])}. "
            f"Expenses: ₹{int(r['Expenses (INR)'])}. Customers: {int(r['Customers'])}. "
            f"Inventory Cost: ₹{int(r['Inventory Cost (INR)'])}. Marketing Spend: ₹{int(r['Marketing Spend (INR)'])}."
        )
        records.append({
            "id": month,
            "month": month,
            "sales": float(r['Sales (INR)']),
            "expenses": float(r['Expenses (INR)']),
            "customers": int(r['Customers']),
            "inventory_cost": float(r['Inventory Cost (INR)']),
            "marketing_spend": float(r['Marketing Spend (INR)']),
            "text": text,
        })

    return records, df

if __name__ == "__main__":
    recs, df = load_and_prepare()
    print(f"Prepared {len(recs)} records")
