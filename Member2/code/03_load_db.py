"""Loads only new or changed rows. Safe to run every hour."""
import hashlib, os
import pandas as pd
import mysql.connector
db = mysql.connector.connect(host="localhost", user=os.getenv("DB_USER", "root"),
    password=os.getenv("DB_PASSWORD", ""), database="ShopSphere_Ecommerce_DB")
cur = db.cursor()

def load(table, df, keys):
    cur.execute("SELECT row_key, row_hash FROM Load_State WHERE table_name=%s", (table,))
    seen = dict(cur.fetchall())
    cols = list(df.columns)
    sql = (f"INSERT INTO {table} ({','.join(cols)}) VALUES ({','.join(['%s']*len(cols))}) "
           "ON DUPLICATE KEY UPDATE " + ",".join(f"{c}=VALUES({c})" for c in cols))
    changed = 0
    for row in df.astype(object).where(df.notna(), None).to_dict("records"):
        key = "|".join(str(row[k]) for k in keys)
        h = hashlib.md5(str(list(row.values())).encode()).hexdigest()
        if seen.get(key) == h:
            continue
        cur.execute(sql, list(row.values()))
        cur.execute("REPLACE INTO Load_State VALUES (%s,%s,%s)", (table, key, h))
        changed += 1
    print(f"{table:12} new or changed: {changed}")

def read(n): return pd.read_csv(f"data/clean/{n}.csv", dtype=str)
o = read("unified_orders")
load("Customers", read("customers")[["customer_id","customer_name","email","mobile_number",
     "city","registration_date"]], ["customer_id"])
load("Products", read("products")[["product_id","product_name","category","brand",
     "unit_price","stock_quantity"]], ["product_id"])
load("Orders", o[["order_id","source_system","source_order_id","customer_id","order_date",
     "order_status"]].drop_duplicates("order_id"), ["order_id"])
load("Order_Items", o[["order_id","product_id","quantity","unit_price"]], ["order_id","product_id"])
load("Payments", read("payments")[["payment_id","order_id","order_reference","payment_date",
     "payment_method","payment_amount","payment_status"]], ["payment_id"])
load("Deliveries", read("deliveries")[["delivery_id","order_id","order_reference",
     "courier_partner","dispatch_date","delivery_date","delivery_status"]], ["delivery_id"])
db.commit()
db.close()
