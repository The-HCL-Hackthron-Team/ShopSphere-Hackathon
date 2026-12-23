import os
import pandas as pd
import mysql.connector
db = mysql.connector.connect(host="localhost", user=os.getenv("DB_USER", "root"),
    password=os.getenv("DB_PASSWORD", ""), database="ShopSphere_Ecommerce_DB")
cur = db.cursor()
cur.execute("SELECT * FROM v_reconciliation ORDER BY issue, reference")
df = pd.DataFrame(cur.fetchall(), columns=[c[0] for c in cur.description])
os.makedirs("reports", exist_ok=True)
df.to_csv("reports/reconciliation_report.csv", index=False)
print(df.issue.value_counts().to_string())
