---
description: Generate synthetic energy trading data from SCADA timestamps
---

# Data Generation Workflow

Inspired by: [BESTenergytrade/simply](https://github.com/BESTenergytrade/simply) (electricity market simulation patterns)

## Prerequisites
- `data/raw/T1.csv` must exist (run `/data-acquisition` first)
- Virtual environment activated
- `pandas`, `numpy` installed

## Steps

1. **Create the trade generation script** at `scripts/generate_trades.py` with the following logic:

   **Core Design:**
   - Read distinct dates from `T1.csv`
   - For each date, generate 20–50 random trades
   - Each trade includes realistic metadata fields

   **Required Columns in output:**
   | Column | Type | Example Values |
   |--------|------|---------------|
   | `Trade_ID` | str | `TRD-00001` |
   | `Trade_Date` | date | `2018-01-03` |
   | `Client_Name` | str | Pool of 15 fictional energy companies |
   | `Region` | str | `Nordic`, `Central_EU`, `Iberian`, `British_Isles`, `Baltic` |
   | `Regulatory_Zone` | str | `Zone_A` through `Zone_E` |
   | `Commodity` | str | `Wind`, `Solar`, `Hydro`, `Biomass` |
   | `Volume_MWh` | float | 50–5000 MWh |
   | `Price_EUR_MWh` | float | 20–120 EUR/MWh |
   | `Total_Revenue_EUR` | float | Volume × Price |
   | `Compliance_Status` | str | 85% `Compliant`, 15% `Under Review` |

2. **Run the generator**:
```powershell
// turbo
python scripts/generate_trades.py
```

3. **Validate the output**:
```powershell
// turbo
python -c "
import pandas as pd
df = pd.read_csv('data/processed/energy_trades.csv')
print(f'Total trades: {len(df)}')
print(f'Date range: {df[\"Trade_Date\"].min()} to {df[\"Trade_Date\"].max()}')
print(f'Unique clients: {df[\"Client_Name\"].nunique()}')
print(f'Regions: {df[\"Region\"].unique()}')
print(f'Compliance breakdown:\n{df[\"Compliance_Status\"].value_counts(normalize=True)}')
"
```

## Success Criteria
- `data/processed/energy_trades.csv` created
- Contains 7,000–18,000 rows (365 days × 20–50 trades/day)
- All 10 columns present with realistic distributions
- Compliance ratio is approximately 85/15
