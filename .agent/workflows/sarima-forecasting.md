---
description: Train a SARIMAX model to forecast 7-day wind turbine power output
---

# SARIMA Forecasting Workflow

Inspired by: GitHub SARIMAX energy demand forecasting projects using `statsmodels`

## Prerequisites
- `data/raw/T1.csv` exists with validated data
- `statsmodels`, `pandas`, `numpy`, `matplotlib` installed

## Steps

1. **Create `scripts/sarima_forecast.py`** with the following pipeline:

   **Step 1 — Load & Resample:**
   ```python
   import pandas as pd
   from statsmodels.tsa.statespace.sarimax import SARIMAX

   df = pd.read_csv('data/raw/T1.csv', parse_dates=['Date/Time'], dayfirst=True)
   df.set_index('Date/Time', inplace=True)

   # Resample 10-min readings to daily mean power
   daily = df['LV ActivePower (kW)'].resample('D').mean().dropna()
   ```

   **Step 2 — Train/Test Split:**
   ```python
   train = daily[:-7]   # All but last 7 days
   test  = daily[-7:]   # Last 7 days for validation
   ```

   **Step 3 — Fit SARIMAX Model:**
   ```python
   # order=(p,d,q) = AR(1), Differencing(1), MA(1)
   # seasonal_order=(P,D,Q,s) = weekly seasonality (s=7)
   model = SARIMAX(train, order=(1,1,1), seasonal_order=(1,1,1,7))
   results = model.fit(disp=False)
   print(results.summary())
   ```

   **Step 4 — Forecast & Export:**
   ```python
   forecast = results.get_forecast(steps=7)
   forecast_df = forecast.summary_frame()
   forecast_df.to_csv('data/processed/power_forecast_7days.csv')
   ```

   **Step 5 — Plot Actual vs Forecast:**
   ```python
   import matplotlib.pyplot as plt

   plt.figure(figsize=(14,6))
   plt.plot(train[-30:], label='Training (last 30d)')
   plt.plot(test, label='Actual (7d)', color='green')
   plt.plot(forecast_df['mean'], label='Forecast (7d)', color='red', linestyle='--')
   plt.fill_between(forecast_df.index,
                     forecast_df['mean_ci_lower'],
                     forecast_df['mean_ci_upper'], alpha=0.2, color='red')
   plt.title('SARIMA 7-Day Power Forecast')
   plt.legend()
   plt.savefig('data/processed/sarima_forecast_plot.png', dpi=150)
   plt.show()
   ```

2. **Run the script**:
```powershell
python scripts/sarima_forecast.py
```

3. **Validate output**:
```powershell
// turbo
python -c "
import pandas as pd
df = pd.read_csv('data/processed/power_forecast_7days.csv')
print(df.head(7))
print(f'Columns: {list(df.columns)}')
"
```

## Tuning Tips
- If AIC is too high, try `order=(2,1,1)` or `(1,1,2)`
- Seasonal period `s=7` assumes weekly patterns — adjust if data shows different cycles
- Use `auto_arima` from `pmdarima` for automated parameter search if needed

## Success Criteria
- `data/processed/power_forecast_7days.csv` contains 7 rows with `mean`, `mean_ci_lower`, `mean_ci_upper`
- Plot saved as `data/processed/sarima_forecast_plot.png`
- Model AIC is reasonable (lower is better)
