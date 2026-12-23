
import os
import pandas as pd

os.makedirs("reports", exist_ok=True)

files = [
    "website_orders",
    "mobile_orders",
    "customers",
    "products",
    "payments",
    "deliveries"
]

summary = []
columns = []

for f in files:

    df = pd.read_csv(
        f"data/raw/{f}.csv",
        dtype=str
    )

    summary.append({
        "dataset": f,
        "rows": len(df),
        "columns": df.shape[1],
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_cells": int(df.isna().sum().sum())
    })

    typed = pd.read_csv(f"data/raw/{f}.csv")

    for c in df.columns:

        columns.append({
            "dataset": f,
            "column": c,
            "data_type": str(typed[c].dtype),
            "missing": int(df[c].isna().sum()),
            "unique": df[c].nunique()
        })

pd.DataFrame(summary).to_csv(
    "reports/profile_summary.csv",
    index=False
)

pd.DataFrame(columns).to_csv(
    "reports/profile_columns.csv",
    index=False
)

print(pd.DataFrame(summary).to_string(index=False))

print("\nProfiling completed successfully!")
