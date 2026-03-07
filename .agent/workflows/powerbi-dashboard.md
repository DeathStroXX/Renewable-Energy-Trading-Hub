---
description: Build the two-page Power BI dashboard for trading and turbine views
---

# Power BI Dashboard Workflow

## Prerequisites
- Power BI Desktop installed
- All CSV files generated:
  - `data/raw/T1.csv`
  - `data/processed/energy_trades.csv`
  - `data/processed/power_forecast_7days.csv`
  - `data/processed/Reconciliation_Receipt.txt`

## Steps

### Page 1: Commercial Trading & Compliance (ETRM View)

1. **Import `energy_trades.csv`** into Power BI

2. **Create a DateTable** using DAX:
   ```dax
   DateTable = CALENDAR(MIN(trades[Trade_Date]), MAX(trades[Trade_Date]))
   ```
   - Add columns: Year, Month, Quarter, WeekDay

3. **Create relationships:**
   - `trades[Trade_Date]` → `DateTable[Date]`

4. **Build Visuals:**
   | Visual | Data | Purpose |
   |--------|------|---------|
   | **Map** | Region → size by Volume_MWh | Trade volume distribution across EU |
   | **Matrix Table** | Client × Commodity × Compliance_Status | Client compliance overview |
   | **Card** | YTD Revenue DAX measure | Revenue KPI |
   | **Slicer** | Region, Date range | Interactive filtering |

5. **DAX Measure — YTD Revenue:**
   ```dax
   YTD_Revenue = TOTALYTD(SUM(trades[Total_Revenue_EUR]), DateTable[Date])
   ```

6. **Conditional Formatting:**
   - Apply background color to `Compliance_Status` column:
     - 🟢 Green = `Compliant`
     - 🟡 Yellow = `Under Review`

### Page 2: Asset Performance & Forecasting (Turbine View)

1. **Import `T1.csv`** and `power_forecast_7days.csv`

2. **Build Visuals:**
   | Visual | Data | Purpose |
   |--------|------|---------|
   | **Line Chart** | Date/Time vs LV ActivePower (actual) + Forecast mean | Actual vs predicted power |
   | **Scatter Plot** | Wind Speed vs Active Power | Power curve / sigmoid relationship |
   | **Area Band** | Forecast confidence interval | Uncertainty visualization |
   | **Card** | Avg daily power, max wind speed | Key turbine KPIs |

3. **Power Curve Scatter Plot:**
   - X-axis: `Wind Speed (m/s)`
   - Y-axis: `LV ActivePower (kW)`
   - Color: by wind direction bins (optional)
   - Should reveal the characteristic sigmoid/S-curve shape

4. **Forecast Overlay:**
   - Append `power_forecast_7days.csv` as a separate query
   - Create a combined line chart showing actual power trailing off and forecast continuing

### Final Polish

5. **Theme & Branding:**
   - Use a professional dark or energy-themed color palette
   - Add a title bar: "Renewable Energy Trading & Asset Forecasting Hub"
   - Add company logo placeholder

6. **Save as** `dashboard/energy_dashboard.pbix`

## Success Criteria
- Two-page interactive dashboard
- Page 1: Map, matrix, YTD card, compliance color coding
- Page 2: Actual + forecast line chart, power curve scatter
- All slicers and cross-filtering work correctly
