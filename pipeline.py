import duckdb

con = duckdb.connect("ecommerce.db")

# -------------------
# BRONZE
# -------------------
con.execute("""
CREATE OR REPLACE TABLE bronze_orders AS
SELECT * FROM read_csv_auto('data/olist_orders_dataset.csv')
""")

con.execute("""
CREATE OR REPLACE TABLE bronze_payments AS
SELECT * FROM read_csv_auto('data/olist_order_payments_dataset.csv')
""")

con.execute("""
CREATE OR REPLACE TABLE bronze_customers AS
SELECT * FROM read_csv_auto('data/olist_customers_dataset.csv')
""")

# -------------------
# SILVER
# -------------------
con.execute("""
CREATE OR REPLACE TABLE silver_orders AS
SELECT DISTINCT
  o.order_id,
  o.customer_id,
  CAST(o.order_purchase_timestamp AS TIMESTAMP) AS order_ts,
  o.order_status
FROM bronze_orders o
WHERE 
  o.order_id IS NOT NULL
  AND o.customer_id IS NOT NULL
  AND o.order_purchase_timestamp IS NOT NULL
""")

# -------------------
# GOLD
# -------------------
con.execute("""
CREATE OR REPLACE TABLE gold_sales AS
SELECT
  DATE(order_ts) AS order_date,
  
  COUNT(DISTINCT o.order_id) AS total_orders,
  
  COUNT(DISTINCT c.customer_unique_id) AS total_customers,
  
  SUM(p.payment_value) AS revenue,
  
  SUM(p.payment_value) / NULLIF(COUNT(DISTINCT o.order_id), 0) AS avg_order_value

FROM silver_orders o

JOIN bronze_payments p
  ON o.order_id = p.order_id

JOIN bronze_customers c
  ON o.customer_id = c.customer_id

WHERE p.payment_value IS NOT NULL

GROUP BY order_date
ORDER BY order_date
""")

# -------------------
# OUTPUT
# -------------------
df = con.execute("SELECT * FROM gold_sales LIMIT 10").fetchdf()
print(df)

print("\n--- DATA QUALITY CHECKS ---")

print("Bronze orders:", con.execute("SELECT COUNT(*) FROM bronze_orders").fetchone()[0])
print("Silver orders:", con.execute("SELECT COUNT(*) FROM silver_orders").fetchone()[0])

print("Null payments:", con.execute(
    "SELECT COUNT(*) FROM bronze_payments WHERE payment_value IS NULL"
).fetchone()[0])

print("Gold rows:", con.execute("SELECT COUNT(*) FROM gold_sales").fetchone()[0])