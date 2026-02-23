import sqlite3, pandas as pd

DB_PATH = "country_income.db"
conn = sqlite3.connect(DB_PATH)

# 1) List all tables
display(pd.read_sql("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;", conn))

# 2) See the schema of the main table
display(pd.read_sql("PRAGMA table_info(country_income);", conn))

# 3) Preview the data (change LIMIT as you like)
display(pd.read_sql("SELECT * FROM country_income LIMIT 20;", conn))

# 4) Run an aggregate query (as a cross-check against Cubes)
qry = """
SELECT
  region,
  SUM(income) AS income_sum,
  AVG(income) AS income_avg,
  MIN(income) AS income_min,
  MAX(income) AS income_max,
  COUNT(*)    AS row_count
FROM country_income
GROUP BY region
ORDER BY region;
"""
display(pd.read_sql(qry, conn))

conn.close()
