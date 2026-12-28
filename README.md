# Excel Report Automation

Turns a messy sales CSV into a clean Excel report with one command.

**For:** small businesses that build the same report by hand each week or month.

## What it does
- Removes exact duplicate rows and standardises region names
- Sets aside rows with a bad date, missing price or invalid quantity, so you can review them
- Writes monthly, region, product and data quality sheets

## Run
    pip install -r requirements.txt
    python make_sample_data.py
    python report.py

To use your own file: `python report.py yourfile.csv`, with columns
`order_id, order_date (YYYY-MM-DD), region, product, quantity, unit_price`.

## Note
The sample data is synthetic. It demonstrates the process, not real business results.

## Projects

- [Sales Customer Analysis](sales-customer-analysis/) - SQL and Python analysis of monthly revenue and customer segments.
