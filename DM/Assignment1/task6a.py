#installation
try:
    import sqlalchemy
    import cubes
    from packaging import version
    # Ensure SQLAlchemy < 2.0 for cubes
    if version.parse(sqlalchemy.__version__) >= version.parse("2.0"):
        raise ImportError("SQLAlchemy 2.x loaded; reinstalling 1.4.x.")
except Exception:
    pass

#reistall
import sys, subprocess
def sh(cmd):
    print(">", cmd)
    subprocess.check_call(cmd, shell=True, stdout=subprocess.DEVNULL)

#conflicts
sh("pip -q uninstall -y ipython-sql google-adk sqlalchemy || true")
#install cubes
sh('pip -q install "sqlalchemy>=1.4,<2.0" cubes')

import os, sqlite3, json, pandas as pd
import sqlalchemy
print("SQLAlchemy:", sqlalchemy.__version__)

#paths
CSV_PATH = "country-income.csv"
DB_PATH  = "country_income.db"
TABLE    = "country_income"
MODEL_PATH = "country_income_model_cubes11_v2.json"

print("\nCWD:", os.getcwd())
print("Files here:", sorted(os.listdir(".")))

df = pd.read_csv(CSV_PATH)
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

with sqlite3.connect(DB_PATH) as conn:
    df.to_sql(TABLE, conn, if_exists="replace", index=False)

print("\nLoaded CSV into SQLite.")
print("Rows:", len(df))
print("Columns:", list(df.columns))
with sqlite3.connect(DB_PATH) as conn:
    print(pd.read_sql("SELECT name FROM sqlite_master WHERE type='table'", conn))

#write json file
model_c11_v2 = {
    "dimensions": [
        {"name": "region", "levels": [{"name": "region", "attributes": ["region"]}]},
        {"name": "age", "levels": [{"name": "age", "attributes": ["age"]}]},
        {"name": "online_shopper", "levels": [{"name": "online_shopper", "attributes": ["online_shopper"]}]}
    ],
    "cubes": [
        {
            "name": "country_income",
            "label": "Country Income",
            "fact": "country_income",
            "dimensions": ["region", "age", "online_shopper"],
            "measures": ["income"],
            "aggregates": [
                {"name": "income_sum", "measure": "income", "function": "sum"},
                {"name": "income_avg", "measure": "income", "function": "avg"},
                {"name": "income_min", "measure": "income", "function": "min"},
                {"name": "income_max", "measure": "income", "function": "max"},
                {"name": "row_count",  "function": "count"}  # COUNT(*)
            ],
            "mappings": {
                "region": "region",
                "age": "age",
                "online_shopper": "online_shopper",
                "income": "income"
            }
        }
    ]
}

with open(MODEL_PATH, "w", encoding="utf-8") as f:
    json.dump(model_c11_v2, f, indent=2)

print("\nModel JSON written to:", os.path.abspath(MODEL_PATH))

#cubes
from cubes import Workspace

db_abs = os.path.abspath(DB_PATH)
model_abs = os.path.abspath(MODEL_PATH)

ws = Workspace()

#attatch sqlite
if hasattr(ws, "add_store"):
    ws.add_store("default", "sql", url=f"sqlite:///{db_abs}")
elif hasattr(ws, "register_default_store"):
    ws.register_default_store("sql", url=f"sqlite:///{db_abs}")
else:
    raise RuntimeError("Workspace lacks add_store/register_default_store; check cubes install.")

ws.import_model(model_abs)

browser = ws.browser("country_income")
print("\nBrowser ready.")

#aggregates
res = browser.aggregate()
summary = {
    "income_sum": res.summary.get("income_sum"),
    "income_avg": res.summary.get("income_avg"),
    "income_min": res.summary.get("income_min"),
    "income_max": res.summary.get("income_max"),
    "row_count":  res.summary.get("row_count"),
}
print("\nOverall summary:")
print(summary)

#functions
def pick(d, *candidates):
    for k in candidates:
        if k in d:
            return d[k]
    return None

#region
res_region = browser.aggregate(drilldown=["region"])
by_region = [{
    "region":     pick(r, "region.region", "region", "region_label"),
    "income_sum": r.get("income_sum"),
    "income_avg": r.get("income_avg"),
    "income_min": r.get("income_min"),
    "income_max": r.get("income_max"),
    "row_count":  r.get("row_count"),
} for r in res_region.cells]
print("\nBy region (first 10 rows):")
print(by_region[:10])

#region x online shopper
res_cross = browser.aggregate(drilldown=["region", "online_shopper"])
by_region_online = [{
    "region":          pick(r, "region.region", "region", "region_label"),
    "online_shopper":  pick(r, "online_shopper.online_shopper", "online_shopper", "online_shopper_label"),
    "income_sum":      r.get("income_sum"),
    "income_avg":      r.get("income_avg"),
    "income_min":      r.get("income_min"),
    "income_max":      r.get("income_max"),
    "row_count":       r.get("row_count"),
} for r in res_cross.cells]
print("\nBy region x online_shopper (first 10 rows):")
print(by_region_online[:10])

#export csvs
pd.DataFrame([summary]).to_csv("cube_summary.csv", index=False)
pd.DataFrame(by_region).to_csv("cube_by_region.csv", index=False)
pd.DataFrame(by_region_online).to_csv("cube_by_region_online.csv", index=False)

print("\nArtifacts written:")
for fn in [
    "cube_summary.csv",
    "cube_by_region.csv",
    "cube_by_region_online.csv",
    MODEL_PATH,
    DB_PATH,
]:
    print(" -", os.path.abspath(fn))