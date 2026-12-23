# ShopSphere E-Commerce Data Integration Platform

One central database and report for website and mobile app orders.

**Data used:** the brief gave column names but no data files, so we used generated sample data.

## Flow
Website and Mobile Orders → Mapping → Cleaning → Unified Dataset → MySQL → Analysis → Reconciliation → Dashboard

## What we did

### Member 1: Data integration
- Profiled the source datasets.
- Mapped website and mobile orders into one unified dataset with a source column.
- Standardised dates, prices and mobile numbers.
- Removed 4 duplicate rows, rejected 1 invalid row and merged 1 duplicate customer.

### Member 2: Database and reconciliation
- Built the MySQL database ShopSphere_Ecommerce_DB with keys and indexes.
- Loaded data incrementally using a hash for each row.
- Built the reconciliation engine and exported its report.

### Member 3: Analysis and dashboard
- Wrote SQL queries for sales, products, customers, payments, delivery and city summaries.
- Built a Power BI dashboard showing orders, revenue, issue count, category sales and product sales.

## Results
| Measure | Value |
|---|---|
| Total orders | 200: 120 website, 80 mobile |
| Revenue, excluding cancelled and returned | 439.20K |
| Reconciliation issues | 92 |

| Issue | Count |
|---|---|
| Paid, no delivery record | 34 |
| Cancelled but paid | 23 |
| Cancelled but marked delivered | 15 |
| No payment record | 11 |
| Amount mismatch | 8 |
| Payment without order | 1 |

## Dashboard
![Dashboard](Member3/screenshots/dashboard_page1.png)

## Folders
- `data` raw and cleaned files
- `scripts` Python pipeline
- `sql` schema, views, reconciliation and analysis
- `reports` profiling, data quality and reconciliation reports
- `docs` data mapping
- `screenshots` working output
- `Member2`, `Member3` each member’s code and outputs

## How to run
1. `pip install -r requirements.txt`
2. `python scripts/01_profile.py`
3. `python scripts/02_clean_integrate.py`
4. Run `sql/01_schema.sql` once in MySQL Workbench.
5. Set `DB_USER` and `DB_PASSWORD`, then run `python scripts/03_load_db.py`
6. Run `sql/02_views.sql`, `sql/03_reconciliation.sql` and `sql/04_analysis.sql`
7. Run `python scripts/04_export_reconciliation.py`

## Pending improvements
- Payment status, delivery status and customer charts on the dashboard.
- Dashboard filters and a monthly revenue trend.
