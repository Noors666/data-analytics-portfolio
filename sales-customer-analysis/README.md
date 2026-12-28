# Sales and Customer Analysis (SQL + Python)

**Questions:** How are sales trending? Which customers matter most, and who is slipping away?

## Results
![Monthly revenue](output/monthly_revenue.png)

| Segment | Customers | Share of revenue |
|---|---|---|
| Inactive | 151 | 67.7% |
| Loyal | 100 | 16.0% |
| Regular | 141 | 8.5% |
| At risk | 7 | 7.8% |

## Segment rules and suggested actions
Rules are applied in this order, as of 1 Jan 2026.
- **Loyal** (6+ orders, last order within 60 days): reward and ask for referrals.
- **At risk** (6+ orders, none for over 90 days): send a win-back offer.
- **Inactive** (fewer than 6 orders, none for over 90 days): low-cost reminder.
- **Regular** (everyone else): encourage the next purchase.

## Run
    pip install -r requirements.txt
    python make_sample_data.py
    python analyze.py

## Limitations
The data is synthetic, so the results illustrate the method only. Segment thresholds should be tuned to each business.
