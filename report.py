"""Cleans a sales CSV and writes a formatted Excel report.
Usage: python report.py [input.csv]"""
import sys
from pathlib import Path
import pandas as pd
from openpyxl.styles import Font

path = sys.argv[1] if len(sys.argv) > 1 else "data/raw_sales.csv"
raw = pd.read_csv(path)

df = raw.drop_duplicates().copy()
duplicates = len(raw) - len(df)
df["region"] = df["region"].str.strip().str.title()
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
bad = df["order_date"].isna() | df["unit_price"].isna() | ~(df["quantity"] > 0)
rejected, df = df[bad], df[~bad].copy()
df["revenue"] = df["quantity"] * df["unit_price"]
df["month"] = df["order_date"].dt.strftime("%Y-%m")

def summarise(col):
    return df.groupby(col, as_index=False).agg(orders=("order_id", "nunique"), revenue=("revenue", "sum"))

quality = pd.DataFrame({
    "check": ["input rows", "duplicates removed", "rows rejected", "clean rows"],
    "rows": [len(raw), duplicates, len(rejected), len(df)],
})
sheets = {
    "Monthly": summarise("month"),
    "Region": summarise("region").sort_values("revenue", ascending=False),
    "Product": summarise("product").sort_values("revenue", ascending=False),
    "Data quality": quality,
    "Rejected rows": rejected,
}
Path("output").mkdir(exist_ok=True)
with pd.ExcelWriter("output/sales_report.xlsx", engine="openpyxl") as writer:
    for name, table in sheets.items():
        table.to_excel(writer, sheet_name=name, index=False)
        ws = writer.sheets[name]
        ws.freeze_panes = "A2"
        for cell in ws[1]:
            cell.font = Font(bold=True)
            ws.column_dimensions[cell.column_letter].width = 20
print(quality.to_string(index=False))
print("Report saved to output/sales_report.xlsx")
