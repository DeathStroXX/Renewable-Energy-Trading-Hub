---
description: Download and prepare the Wind Turbine SCADA dataset (T1.csv)
---

# Data Acquisition Workflow

Inspired by: [sltzgs/OpenWindSCADA](https://github.com/sltzgs/OpenWindSCADA)

## Prerequisites
- Virtual environment activated (`.venv\Scripts\activate`)
- `pandas` installed

## Steps

1. **Download the SCADA dataset** from Kaggle:
   - URL: https://www.kaggle.com/datasets/berkerisen/wind-turbine-scada-dataset
   - Save the file as `data/raw/T1.csv`

2. **Validate the download** by running a quick sanity check:
```powershell
// turbo
python -c "import pandas as pd; df = pd.read_csv('data/raw/T1.csv'); print(f'Rows: {len(df)}, Columns: {list(df.columns)}')"
```

3. **Verify expected columns exist** — the dataset should contain:
   - `Date/Time` — timestamp of the reading
   - `LV ActivePower (kW)` — actual turbine power output
   - `Wind Speed (m/s)` — measured wind speed
   - `Theoretical_Power_Curve (KWh)` — theoretical expected output
   - `Wind Direction (°)` — wind direction in degrees

4. **Check for missing values and date range**:
```powershell
// turbo
python -c "
import pandas as pd
df = pd.read_csv('data/raw/T1.csv')
print('Date range:', df['Date/Time'].min(), 'to', df['Date/Time'].max())
print('Missing values:\n', df.isnull().sum())
print('Shape:', df.shape)
"
```

5. **Confirm the file is in `.gitignore`** — `*.csv` should already be listed, so CSV files won't be committed.

## Success Criteria
- `data/raw/T1.csv` exists with ~50,000+ rows
- All 5 expected columns are present
- Date range spans approximately 1 year of 10-minute SCADA readings
