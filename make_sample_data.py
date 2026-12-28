"""Creates deliberately messy SYNTHETIC sales data."""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 1000
df = pd.DataFrame({
    "order_id": np.arange(1, n + 1),
    "order_date": (pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), "D")).strftime("%Y-%m-%d"),
    "region": rng.choice(["North", "south ", "EAST", "West"], n),
    "product": rng.choice(["Keyboard", "Mouse", "Monitor", "Webcam"], n),
    "quantity": rng.integers(1, 6, n),
    "unit_price": rng.choice([499, 999, 1499, 7999], n).astype(float),
})
df.loc[rng.choice(n, 30, replace=False), "unit_price"] = np.nan
df.loc[rng.choice(n, 10, replace=False), "quantity"] = -1
df = pd.concat([df, df.sample(25, random_state=1)])
Path("data").mkdir(exist_ok=True)
df.to_csv("data/raw_sales.csv", index=False)
