import pandas as pd
import os

# Create output folder
os.makedirs("OUTPUT", exist_ok=True)

# Read
orders = pd.read_csv("INPUT DATA/RAW/orders.csv")
users = pd.read_json("INPUT DATA/RAW/users.json")

# Clean
orders["amount"] = pd.to_numeric(orders["amount"], errors="coerce")
orders["date"] = pd.to_datetime(orders["date"], errors="coerce")
orders = orders.dropna(subset=["amount", "date", "user_id"])
orders = orders[orders["amount"] > 0]

# Enrich
df = orders.merge(users, on="user_id", how="inner")
df["city"] = df["city"].str.upper()

df["amount_level"] = pd.cut(
    df["amount"],
    bins=[0, 99, 200, float("inf")],
    labels=["LOW", "MEDIUM", "HIGH"]
)

# Time
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df = df[df["year"] == 2024]
df["date"] = df["date"].dt.strftime("%Y-%m-%d")

# Aggregation 1: User
user_summary = df.groupby(
    ["user_id", "name", "city"]
).agg(
    total_spent=("amount", "sum"),
    total_orders=("order_id", "count"),
    first_order=("date", "min"),
    last_order=("date", "max")
).reset_index()

# Ranking
user_summary["rank"] = user_summary["total_spent"].rank(
    ascending=False, method="dense"
)

top_users = (
    user_summary[user_summary["rank"] <= 3]
    .sort_values("total_spent", ascending=False)
)

# Aggregation 2: City + Category
city_category = df.groupby(
    ["city", "category"]
).agg(
    total_revenue=("amount", "sum"),
    avg_order_value=("amount", "mean")
).reset_index()

city_category["avg_order_value"] = city_category["avg_order_value"].round(2)

# Reorder columns
df = df[
    ["order_id", "user_id", "name", "city", "category",
     "amount", "amount_level", "date", "month"]
]

# Export
df.to_csv("OUTPUT/clean_orders.csv", index=False)
user_summary.to_csv("OUTPUT/user_summary.csv", index=False)
city_category.to_csv("OUTPUT/city_category_summary.csv", index=False)
top_users.to_csv("OUTPUT/top_users.csv", index=False)

df.to_json("OUTPUT/clean_orders.json", orient="records")
user_summary.to_json("OUTPUT/user_summary.json", orient="records")
city_category.to_json("OUTPUT/city_category_summary.json", orient="records")
top_users.to_json("OUTPUT/top_users.json", orient="records")

print("✅ ETL Pipeline Completed Successfully")
