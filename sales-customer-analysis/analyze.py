"""Runs queries.sql on the orders and saves result tables and a chart."""
import sqlite3
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

con = sqlite3.connect(":memory:")
pd.read_csv("data/orders.csv").to_sql("orders", con, index=False)
Path("output").mkdir(exist_ok=True)

results = {}
for block in Path("queries.sql").read_text().split("-- name: ")[1:]:
    name, query = block.split("\n", 1)
    results[name] = pd.read_sql(query, con)
    results[name].to_csv(f"output/{name}.csv", index=False)
    print(f"\n{name}\n{results[name].to_string(index=False)}")

m = results["monthly_sales"]
plt.figure(figsize=(10, 4))
plt.bar(m["month"], m["revenue"])
plt.title("Monthly revenue (synthetic data)")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/monthly_revenue.png", dpi=150)
