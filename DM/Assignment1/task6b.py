import pandas as pd
from cubes import Cell
try:
    from cubes import RangeCut
    HAS_RANGECUT = True
except Exception:
    HAS_RANGECUT = False

def as_df_summary(res):
    return pd.DataFrame([{
        "income_sum": res.summary.get("income_sum"),
        "income_avg": res.summary.get("income_avg"),
        "income_min": res.summary.get("income_min"),
        "income_max": res.summary.get("income_max"),
        "row_count":  res.summary.get("row_count"),
    }])

def pick(d, *candidates):
    for k in candidates:
        if k in d:
            return d[k]
    return None

# (i) the whole data cube
res_whole = browser.aggregate()
df_whole = as_df_summary(res_whole)

# (ii) results per region
res_region = browser.aggregate(drilldown=["region"])
df_region = pd.DataFrame([{
    "region":     pick(r, "region.region", "region", "region_label"),
    "income_sum": r.get("income_sum"),
    "income_avg": r.get("income_avg"),
    "income_min": r.get("income_min"),
    "income_max": r.get("income_max"),
    "row_count":  r.get("row_count"),
} for r in res_region.cells])

# (iii) results per online shopping activity
res_shop = browser.aggregate(drilldown=["online_shopper"])
df_shop = pd.DataFrame([{
    "online_shopper": pick(r, "online_shopper.online_shopper", "online_shopper", "online_shopper_label"),
    "income_sum":     r.get("income_sum"),
    "income_avg":     r.get("income_avg"),
    "income_min":     r.get("income_min"),
    "income_max":     r.get("income_max"),
    "row_count":      r.get("row_count"), 
} for r in res_shop.cells])

# (iv) results for all people aged between 40 and 50
age_cell = Cell(browser.cube, cuts=[RangeCut("age", [40], [50])])
res_age4050 = browser.aggregate(cell=age_cell)
df_age4050 = as_df_summary(res_age4050)

# display
print("i) Whole data cube")
display(df_whole.style.set_caption("Whole Cube Summary"))

print("ii) Results per region")
display(df_region.style.set_caption("By Region"))

print("iii) Results per online shopping activity")
display(df_shop.style.set_caption("By Online Shopper"))

print("iv) Results for age between 40 and 50 (inclusive)")
display(df_age4050.style.set_caption("Age 40–50 Summary"))
