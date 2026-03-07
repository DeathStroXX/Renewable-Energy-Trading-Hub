# Project Progress Log
**Project:** Renewable Energy Trading & Asset Forecasting Hub
**Last Updated:** 2026-02-27

---

## ✅ Phase 0: Initial Project Setup — COMPLETE

These were the very first steps taken before any coding began.

### Step 1 — Clone the Repository
SSH clone failed (no public key on machine), so switched to HTTPS:
```powershell
# ❌ Failed (no SSH key configured)
git clone git@github.com:DeathStroXX/Renewable-Energy-Trading-Hub.git

# ✅ Worked
git clone https://github.com/DeathStroXX/Renewable-Energy-Trading-Hub.git
```

### Step 2 — Navigate into the Project
```powershell
cd .\Renewable-Energy-Trading-Hub\
```

### Step 3 — Create the Virtual Environment
Standard `python -m venv venv` timed out during pip setup, so used `--without-pip`:
```powershell
# ❌ Failed (pip download timed out / KeyboardInterrupt)
python -m venv venv

# ✅ Worked — creates venv without downloading pip
python -m venv .venv --without-pip

# ✅ Then install pip from bundled local copy (no internet needed)
.venv\Scripts\activate
python -m ensurepip --upgrade
```
→ pip **24.3.1** installed successfully

### Step 4 — Create Directory Structure
```powershell
New-Item -ItemType Directory -Force -Path "data", "data/raw", "data/processed", "sql", "notebooks", "scripts", "dashboard"
```
Result:
```
data/
  raw/         ← T1.csv will go here (Kaggle download — pending)
  processed/   ← generated CSVs will go here
sql/           ← schema and queries
scripts/       ← Python automation scripts
notebooks/     ← Jupyter notebooks (SARIMA exploration)
dashboard/     ← Power BI .pbix file
```

### Step 5 — Create .gitignore
```powershell
# Used Add-Content (NOT echo >>) to avoid UTF-16 encoding issues on Windows
Add-Content -Path ".gitignore" -Value "venv/", "__pycache__/", ".DS_Store", "*.csv"
```
Contents of `.gitignore`:
```
venv/
__pycache__/
.DS_Store
*.csv
```

### Step 6 — Create requirements.txt
File created at project root with the following content:
```
pandas
numpy
statsmodels
matplotlib
seaborn
psycopg2-binary
jupyter
openpyxl
```

### Step 7 — Install Dependencies
```powershell
.venv\Scripts\activate
pip install -r requirements.txt
```
→ All 8 packages (+ their dependencies) installed successfully into `.venv`

---

## ✅ Phase 1: Environment & Orchestration — COMPLETE

---

## ✅ Phase 2: Data Acquisition — COMPLETE

### Decision Log
- **Data Source Chosen:** Kaggle "Wind Turbine Scada Dataset" (T1.csv)
- **Reason:** Contains real measured `LV ActivePower (kW)` values from an actual turbine sensor — critical for SARIMA accuracy.
- **Rejected Alternative:** Open-Meteo API — provides wind speed only; power output would have to be simulated via a power curve formula (less accurate for forecasting).

### Validation Results
- **File:** `data/raw/T1.csv` (3.97 MB)
- **Rows:** 50,530
- **Columns:** `Date/Time`, `LV ActivePower (kW)`, `Wind Speed (m/s)`, `Theoretical_Power_Curve (KWh)`, `Wind Direction (°)`
- **Date range:** 01 01 2018 00:00 → 31 12 2018 23:50 (10-minute intervals)
- **Date format:** `%d %m %Y %H:%M`

---

## ✅ Phase 3: Data Generation — COMPLETE

### Script: `scripts/generate_trades.py`
- Reads distinct dates from `data/raw/T1.csv`
- Generates 20–50 random trades per day
- Output: `data/processed/energy_trades.csv`

### Generation Results
- **Total trades:** 12,523
- **Trading days:** 356
- **Date range:** 2018-01-01 to 2018-12-31
- **Clients (6):** Iberdrola, RWE, Enel, Vattenfall, Orsted, E.ON
- **Regions (4):** EU-North (Sweden), EU-Central (Germany), EU-South (Italy), EU-West (France)
- **Regulatory Zones:** Zone-A (North), Zone-B (others)
- **Columns (8):** Trade_ID, Trade_Date, Client_Name, Region, Regulatory_Zone, Compliance_Status, Volume_MWh, Price_EUR_MWh
- **Compliance split:** ~60% Compliant, ~20% Missing Documentation, ~20% Under Review

---

## ⏳ Phase 4: SQL Data Engineering — NOT STARTED

**Planned files:**
- `sql/schema.sql` — tables: `turbine_readings`, `trades`, `clients`, `regions`
- `sql/analytical_queries.sql`:
  - Query A: Running totals via `SUM() OVER(PARTITION BY ...)`
  - Query B: Sensor gap detection via `LAG()` (outages > 10 min)
- `scripts/load_db.py` — loads CSVs into PostgreSQL `energy_db`

---

## ⏳ Phase 5: Modeling & Automation — NOT STARTED

**Planned files:**
- `scripts/sarima_forecast.py` — SARIMAX model, 7-day power forecast → `power_forecast_7days.csv`
- `scripts/daily_reconciliation.py` — daily trade batch report → `Reconciliation_Receipt.txt`

---

## ⏳ Phase 6: Power BI Dashboard — NOT STARTED

**Planned pages:**
- **Page 1 (ETRM View):** Map of trade volumes by EU region, compliance matrix, YTD revenue DAX measure
- **Page 2 (Turbine View):** Actual + forecasted power line chart, wind speed vs. power scatter plot

---

## 📝 Notes & Decisions
| Date | Decision | Reason |
|------|----------|--------|
| 2026-02-27 | Used HTTPS clone instead of SSH | No SSH public key on machine |
| 2026-02-27 | Used `--without-pip` for venv | pip download timed out on standard venv creation |
| 2026-02-27 | Chose Kaggle over Open-Meteo | Real power output data needed for SARIMA; Open-Meteo only provides wind speed |
