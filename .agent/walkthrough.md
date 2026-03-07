# Step 1: Data Acquisition — Walkthrough

## What Was Done

### Phase 2: T1.csv Acquisition & Validation
- User downloaded `T1.csv` from Kaggle → `data/raw/T1.csv`
- **Validated:** 50,530 rows, 5 columns, date range 2018-01-01 to 2018-12-31

### Phase 3: Trade Data Generation
- User authored [generate_trades.py](file:///e:/Practice/Engergy%20project/Renewable-Energy-Trading-Hub/scripts/generate_trades.py)
- **Fix applied:** Removed stray `python` text on line 1 (copy-paste artifact from markdown)
- **Ran successfully:** 12,523 trades generated across 356 trading days

## Validation Results

| Metric | T1.csv (SCADA) | energy_trades.csv |
|--------|---------------|-------------------|
| Rows | 50,530 | 12,523 |
| Columns | 5 | 8 |
| Date range | 2018-01-01 → 2018-12-31 | 2018-01-01 → 2018-12-31 |
| File location | `data/raw/` | `data/processed/` |

### Trade Data Breakdown
- **Clients:** Iberdrola, RWE, Enel, Vattenfall, Orsted, E.ON
- **Regions:** EU-North, EU-Central, EU-South, EU-West
- **Compliance:** ~60% Compliant / ~20% Missing Docs / ~20% Under Review

> [!NOTE]
> Your script uses 8 columns (no `Commodity` or `Total_Revenue_EUR`) and 3 compliance statuses vs. the original framework spec of 10 columns and 2 statuses. This is fine — the data will work for the downstream SQL and Power BI phases.

## Next Steps
- **Step 2 (Framework):** Database & SQL Phase — create schema, load data, write analytical queries
