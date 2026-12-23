
import os
import random
import pandas as pd

random.seed(7)

os.makedirs("data/raw", exist_ok=True)

def save(rows, name):
    pd.DataFrame(rows).to_csv(
        f"data/raw/{name}.csv",
        index=False
    )

names = [
    "Asha", "Ravi", "Meena", "Kiran", "Divya",
    "Arjun", "Sneha", "Vikram", "Priya", "Rahul"
]

cities = ["Bengaluru", "Chennai", "Hyderabad", "Mumbai"]

# Generate customers
cust = [
    dict(
        customer_id=f"C{i:03}",
        customer_name=f"{random.choice(names)} {chr(65+i%26)}",
        email=f"user{i}@mail.com",
        mobile_number=f"98{i:08}",
        city=random.choice(cities),
        registration_date="2025-01-15"
    )
    for i in range(1, 41)
]

cust.append({
    **cust[0],
    "customer_id": "C901",
    "mobile_number": "+91 " + cust[0]["mobile_number"]
})

save(cust, "customers")

# Generate products
prod = [
    dict(
        product_id=f"PROD{100+i}",
        product_name=f"Product {i}",
        category=random.choice(
            ["Electronics", "Fashion", "Home", "Books"]
        ),
        brand=random.choice(["Acme", "Zen", "Nova"]),
        unit_price=random.choice([250, 500, 999, 1500, 5000]),
        stock_quantity=random.randint(2, 200)
    )
    for i in range(1, 16)
]

save(prod, "products")

# Product mapping
save([
    dict(
        item_code=f"ITEM{500+i}",
        product_id=f"PROD{100+i}"
    )
    for i in range(1, 16)
], "product_mapping")

web, mob, pay, dlv = [], [], [], []

# Generate orders
for n in range(1, 201):

    c = random.choice(cust[:40])
    i = random.randrange(15)

    p = prod[i]
    q = random.randint(1, 3)

    day = (
        pd.Timestamp("2026-07-01")
        + pd.Timedelta(days=random.randrange(150))
    )

    status = random.choice(
        ["Delivered"] * 5 +
        ["Cancelled", "Shipped", "Returned", "Placed"]
    )

    if n <= 120:

        oid = f"W{n:04}"

        web.append(dict(
            website_order_id=oid,
            customer_id=c["customer_id"],
            product_id=p["product_id"],
            order_date=day.strftime("%Y-%m-%d"),
            quantity=q,
            unit_price=p["unit_price"],
            order_status=status
        ))

    else:

        oid = f"M{n:04}"

        mob.append(dict(
            mobile_order_id=oid,
            customer_mobile="+91-" + c["mobile_number"],
            item_code=f"ITEM{501+i}",
            purchase_date=day.strftime("%d/%m/%Y"),
            item_quantity=q,
            selling_price=f"Rs. {p['unit_price']:,}",
            status=status.upper()
        ))

    amount = q * p["unit_price"]

    if n % 17:
        pay.append(dict(
            payment_id=f"PAY{n:04}",
            order_reference=oid,
            payment_date=day.strftime("%Y-%m-%d"),
            payment_method=random.choice(["UPI", "Card", "COD"]),
            payment_amount=(
                round(amount * 0.9, 2)
                if n % 23 == 0 else amount
            ),
            payment_status=(
                "Failed" if n % 19 == 0 else "Success"
            )
        ))

    if n % 13 and status != "Placed":

        ds = {
            "Delivered": "Delivered",
            "Returned": "Returned",
            "Shipped": "In Transit",
            "Cancelled": "Cancelled"
        }[status]

        if status == "Cancelled" and n % 2:
            ds = "Delivered"

        dlv.append(dict(
            delivery_id=f"D{n:04}",
            order_reference=oid,
            courier_partner=random.choice(
                ["BlueDart", "Delhivery"]
            ),
            dispatch_date=day.strftime("%Y-%m-%d"),
            delivery_date=(
                (day + pd.Timedelta(days=3)).strftime("%Y-%m-%d")
                if ds == "Delivered" else ""
            ),
            delivery_status=ds
        ))

# Add intentional duplicate and invalid records
web += web[:4]

web.append({
    **web[5],
    "website_order_id": "W9999",
    "product_id": "PROD999"
})

pay.append(dict(
    payment_id="PAY9999",
    order_reference="X0000",
    payment_date="2026-08-01",
    payment_method="UPI",
    payment_amount=750,
    payment_status="Success"
))

# Save CSV files
for rows, name in [
    (web, "website_orders"),
    (mob, "mobile_orders"),
    (pay, "payments"),
    (dlv, "deliveries")
]:
    save(rows, name)

print("Sample data generated successfully!")
print("Files saved inside data/raw/")
