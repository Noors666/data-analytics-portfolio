"""Generate deterministic synthetic sales data for the sales analysis."""
from pathlib import Path

import numpy as np
import pandas as pd


RNG = np.random.default_rng(2025)
DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_DIR.mkdir(exist_ok=True)

months = pd.date_range("2025-01-01", "2025-12-31", freq="D")
target_revenue = [
    325000, 248000, 290000, 350000, 345000, 312000,
    309000, 296000, 278000, 285000, 330000, 282000,
]

rows = []
customer_id = 1

for segment, count, min_orders, max_orders, date_start, date_end in [
    ("loyal", 100, 6, 10, "2025-10-03", "2025-12-31"),
    ("at_risk", 7, 6, 10, "2025-01-01", "2025-10-02"),
    ("inactive", 151, 1, 5, "2025-01-01", "2025-10-02"),
    ("regular", 141, 1, 5, "2025-10-03", "2025-12-31"),
]:
    for _ in range(count):
        order_count = int(RNG.integers(min_orders, max_orders + 1))
        dates = pd.to_datetime(
            RNG.choice(pd.date_range(date_start, date_end), size=order_count)
        )
        for order_date in dates:
            amount = round(float(RNG.uniform(150, 900)), 2)
            rows.append({
                "order_id": len(rows) + 1,
                "order_date": order_date.strftime("%Y-%m-%d"),
                "customer_id": customer_id,
                "amount": amount,
            })
        customer_id += 1

df = pd.DataFrame(rows)

# Scale each month toward the chart targets while preserving segment behavior.
df["month"] = df["order_date"].str[:7]
scaled = []
for month, target in zip([f"2025-{i:02d}" for i in range(1, 13)], target_revenue):
    month_rows = df[df["month"] == month].copy()
    if month_rows.empty:
        continue
    month_rows["amount"] = month_rows["amount"] * target / month_rows["amount"].sum()
    month_rows["amount"] = month_rows["amount"].round(2)
    scaled.append(month_rows.drop(columns="month"))

pd.concat(scaled).sort_values(["order_date", "order_id"]).to_csv(
    DATA_DIR / "orders.csv", index=False
)
print(f"Created {DATA_DIR / 'orders.csv'} with {sum(len(x) for x in scaled)} orders")
