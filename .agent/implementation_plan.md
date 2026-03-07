# Step 1: Data Acquisition & Generation

Framework Step 1 covers two things: **acquiring the raw wind turbine SCADA data** and **generating synthetic energy trading data**. This maps to Phases 2 & 3 in `Details.md`.

## User Review Required

> [!IMPORTANT]
> **T1.csv must be manually downloaded from Kaggle.** The dataset requires a Kaggle account and cannot be downloaded via script. You need to:
> 1. Go to https://www.kaggle.com/datasets/berkerisen/wind-turbine-scada-dataset
> 2. Download `T1.csv`
> 3. Place it at `data/raw/T1.csv`
> 
> Once the file is in place, I will proceed with validation and trade data generation.

---

## Proposed Changes

### Phase 2: Data Acquisition (Manual + Validation)

#### [MANUAL] Download T1.csv
- Download from Kaggle and place at `data/raw/T1.csv`

#### [AUTOMATED] Validate T1.csv
- Validate row count (~50,000+ rows), column names, date range, and missing values
- Expected columns: `Date/Time`, `LV ActivePower (kW)`, `Wind Speed (m/s)`, `Theoretical_Power_Curve (KWh)`, `Wind Direction (°)`

---

### Phase 3: Data Generation

#### [NEW] [generate_trades.py](file:///e:/Practice/Engergy%20project/Renewable-Energy-Trading-Hub/scripts/generate_trades.py)

Python script to generate synthetic energy trading data:
- Reads distinct dates from `data/raw/T1.csv`
- Generates 20–50 random trades per day
- 10 columns: `Trade_ID`, `Trade_Date`, `Client_Name`, `Region`, `Regulatory_Zone`, `Commodity`, `Volume_MWh`, `Price_EUR_MWh`, `Total_Revenue_EUR`, `Compliance_Status`
- Pool of 15 fictional energy companies
- 5 regions: `Nordic`, `Central_EU`, `Iberian`, `British_Isles`, `Baltic`
- 5 regulatory zones: `Zone_A` through `Zone_E`
- 4 commodities: `Wind`, `Solar`, `Hydro`, `Biomass`
- ~85% Compliant / ~15% Under Review
- Output: `data/processed/energy_trades.csv`

---

## Verification Plan

### Automated Tests
All run from the project root with the virtual environment activated.

**1. Validate T1.csv:**
```powershell
python -c "import pandas as pd; df = pd.read_csv('data/raw/T1.csv'); print(f'Rows: {len(df)}, Columns: {list(df.columns)}')"
```

**2. Check T1.csv date range and missing values:**
```powershell
python -c "
import pandas as pd
df = pd.read_csv('data/raw/T1.csv')
print('Date range:', df['Date/Time'].min(), 'to', df['Date/Time'].max())
print('Missing values:\n', df.isnull().sum())
print('Shape:', df.shape)
"
```

**3. Run trade generator and validate output:**
```powershell
python scripts/generate_trades.py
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

### Success Criteria
- `data/raw/T1.csv` exists with ~50,000+ rows and all 5 expected columns
- `data/processed/energy_trades.csv` has 7,000–18,000 rows with all 10 columns
- Compliance ratio is approximately 85/15
