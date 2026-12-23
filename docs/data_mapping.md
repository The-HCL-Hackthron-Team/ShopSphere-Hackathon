
# ShopSphere – Data Mapping Document

## 1. Objective
To integrate website and mobile orders into one unified dataset.

## 2. Order ID Mapping

| Unified Column | Website Column | Mobile Column |
|---|---|---|
| order_id | website_order_id | mobile_order_id |
| source_system | Website | Mobile |
| customer_id | customer_id | customer_mobile |
| product_id | product_id | item_code |
| order_date | order_date | purchase_date |
| quantity | quantity | item_quantity |
| unit_price | unit_price | selling_price |
| order_status | order_status | status |

## 3. Transformation Rules

1. Add WEB- prefix to website orders.
2. Add MOB- prefix to mobile orders.
3. Match customers using the last 10 digits of mobile number and customer name.
4. Convert item_code into product_id using product_mapping.csv.
5. Convert all dates into YYYY-MM-DD format.
6. Convert prices into numeric values.
7. Convert order status into uppercase.
8. Remove duplicate orders.
9. Reject records with missing IDs or dates, unknown products, invalid quantities or invalid prices.

## 4. Output Files

- customers.csv
- products.csv
- unified_orders.csv
- payments.csv
- deliveries.csv
- rejects.csv

## 5. Conclusion

Website and mobile order data are cleaned, standardized and integrated into a unified dataset for further database loading and analysis.
