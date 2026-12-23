
import os
import pandas as pd

os.makedirs("data/clean", exist_ok=True)
os.makedirs("reports", exist_ok=True)


def read(name):
    df = pd.read_csv(f"data/raw/{name}.csv", dtype=str)
    df.columns = df.columns.str.strip().str.lower()
    return df.apply(lambda s: s.str.strip())


def mobile(s):
    return (
        s.fillna("")
        .str.replace(r"\D", "", regex=True)
        .str[-10:]
    )


def money(s):
    s = s.fillna("").str.replace(
        r"(?i)rs\.?|inr|₹|,|\s", "", regex=True
    )
    return pd.to_numeric(s, errors="coerce")


def date(s):
    out = pd.Series(pd.NaT, index=s.index)

    for fmt in [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%d-%m-%Y",
        "%d %b %Y"
    ]:
        out = out.fillna(
            pd.to_datetime(s, format=fmt, errors="coerce")
        )

    return out.dt.strftime("%Y-%m-%d")


def status(s):
    s = (
        s.fillna("UNKNOWN")
        .str.upper()
        .str.replace(" ", "_")
    )

    return s.replace({
        "CANCELED": "CANCELLED",
        "PAID": "SUCCESS",
        "COMPLETED": "SUCCESS"
    })


# 1. Clean customers
c = read("customers")

c["mobile_number"] = mobile(c["mobile_number"])
c["registration_date"] = date(c["registration_date"])

key = (
    c["mobile_number"]
    + "|"
    + c["customer_name"].fillna("").str.lower()
)

key = key.where(
    c["mobile_number"].str.len() == 10,
    c["customer_id"]
)

c["master_id"] = c.groupby(key)["customer_id"].transform("first")

id_map = dict(zip(c["customer_id"], c["master_id"]))

customers = (
    c[c["customer_id"] == c["master_id"]]
    .drop(columns="master_id")
    .drop_duplicates("customer_id")
)

valid = customers[customers["mobile_number"].str.len() == 10]

unique_mobile = valid.drop_duplicates(
    "mobile_number",
    keep=False
)

mob_map = dict(zip(
    unique_mobile["mobile_number"],
    unique_mobile["customer_id"]
))


# 2. Clean products
p = read("products").drop_duplicates("product_id")

p["unit_price"] = money(p["unit_price"])

p["stock_quantity"] = (
    pd.to_numeric(p["stock_quantity"], errors="coerce")
    .fillna(0)
    .astype(int)
)

item_map = dict(
    read("product_mapping")[["item_code", "product_id"]].values
)


# 3. Process website orders
w = read("website_orders").rename(
    columns={"website_order_id": "source_order_id"}
)

w["source_system"] = "Website"
w["prefix"] = "WEB-"
w["customer_id"] = w["customer_id"].map(id_map)


# 4. Process mobile orders
m = read("mobile_orders").rename(columns={
    "mobile_order_id": "source_order_id",
    "purchase_date": "order_date",
    "item_quantity": "quantity",
    "selling_price": "unit_price",
    "status": "order_status"
})

m["source_system"] = "Mobile"
m["prefix"] = "MOB-"

m["customer_id"] = mobile(m["customer_mobile"]).map(mob_map)
m["product_id"] = m["item_code"].map(item_map)


# 5. Combine website and mobile orders
cols = [
    "source_system",
    "prefix",
    "source_order_id",
    "customer_id",
    "product_id",
    "order_date",
    "quantity",
    "unit_price",
    "order_status"
]

o = pd.concat(
    [w[cols], m[cols]],
    ignore_index=True
)

raw_count = len(o)

o["order_id"] = o["prefix"] + o["source_order_id"]
o["order_date"] = date(o["order_date"])

o["quantity"] = pd.to_numeric(
    o["quantity"], errors="coerce"
)

o["unit_price"] = money(o["unit_price"])
o["order_status"] = status(o["order_status"])

o = (
    o.drop(columns="prefix")
    .drop_duplicates(["order_id", "product_id"])
)

dups = raw_count - len(o)


# 6. Identify rejected orders
bad = (
    o["source_order_id"].isna()
    | o["order_date"].isna()
    | ~o["product_id"].isin(p["product_id"])
    | ~(o["quantity"] > 0)
    | ~(o["unit_price"] > 0)
)

o[bad].to_csv("data/clean/rejects.csv", index=False)

o = o[~bad].copy()

o["quantity"] = o["quantity"].astype(int)

o["order_amount"] = o["quantity"] * o["unit_price"]


# 7. Clean payments
refs = dict(zip(o["source_order_id"], o["order_id"]))

pay = read("payments").drop_duplicates("payment_id")

pay["payment_amount"] = money(pay["payment_amount"])
pay["payment_date"] = date(pay["payment_date"])
pay["payment_status"] = status(pay["payment_status"])
pay["order_id"] = pay["order_reference"].map(refs)


# 8. Clean deliveries
d = read("deliveries").drop_duplicates("delivery_id")

d["dispatch_date"] = date(d["dispatch_date"])
d["delivery_date"] = date(d["delivery_date"])
d["delivery_status"] = status(d["delivery_status"])
d["order_id"] = d["order_reference"].map(refs)


# 9. Save clean datasets
order_cols = [
    "order_id",
    "source_system",
    "source_order_id",
    "customer_id",
    "product_id",
    "order_date",
    "quantity",
    "unit_price",
    "order_amount",
    "order_status"
]

for df, name in [
    (customers, "customers"),
    (p, "products"),
    (o[order_cols], "unified_orders"),
    (pay, "payments"),
    (d, "deliveries")
]:
    df.to_csv(f"data/clean/{name}.csv", index=False)


# 10. Generate data quality report
paid = (
    pay[pay["payment_status"] == "SUCCESS"]
    .groupby("order_id")["payment_amount"]
    .sum()
)

amt = o.groupby("order_id")["order_amount"].sum()

dq = {
    "raw_order_rows": raw_count,
    "duplicate_rows_removed": dups,
    "rejected_rows": int(bad.sum()),
    "clean_order_rows": len(o),
    "customers_merged": len(c) - len(customers),
    "orders_without_customer": int(o["customer_id"].isna().sum()),
    "orders_without_payment": int(
        (~amt.index.isin(pay["order_id"].dropna())).sum()
    ),
    "orders_without_delivery": int(
        (~amt.index.isin(d["order_id"].dropna())).sum()
    ),
    "payment_amount_mismatches": int(
        ((paid - amt.reindex(paid.index)).abs() > 0.01).sum()
    ),
    "orphan_payments": int(pay["order_id"].isna().sum())
}

pd.Series(dq, name="count").rename_axis("check").to_csv(
    "reports/data_quality_summary.csv"
)

for k, v in dq.items():
    print(f"{k:28}{v}")

print("\nData cleaning and integration completed!")
