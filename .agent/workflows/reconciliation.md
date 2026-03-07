---
description: Generate daily trade reconciliation batch reports
---

# Daily Reconciliation Workflow

Inspired by: [aryeko/trading-system](https://github.com/aryeko/trading-system) (daily risk checks & reports)

## Prerequisites
- `data/processed/energy_trades.csv` exists
- `pandas` installed

## Steps

1. **Create `scripts/daily_reconciliation.py`** that simulates a daily batch job:

   **Logic:**
   ```python
   import pandas as pd
   from datetime import datetime

   df = pd.read_csv('data/processed/energy_trades.csv', parse_dates=['Trade_Date'])

   # Pick the latest trade date as "today"
   latest_date = df['Trade_Date'].max()
   daily = df[df['Trade_Date'] == latest_date]

   # Aggregate
   summary = {
       'Report_Date': latest_date.strftime('%Y-%m-%d'),
       'Total_Trades': len(daily),
       'Total_Volume_MWh': daily['Volume_MWh'].sum(),
       'Total_Revenue_EUR': daily['Total_Revenue_EUR'].sum(),
       'Avg_Price_EUR_MWh': daily['Price_EUR_MWh'].mean(),
       'Compliant_Count': len(daily[daily['Compliance_Status'] == 'Compliant']),
       'Under_Review_Count': len(daily[daily['Compliance_Status'] == 'Under Review']),
   }

   # Per-region breakdown
   region_summary = daily.groupby('Region').agg(
       Trades=('Trade_ID', 'count'),
       Volume=('Volume_MWh', 'sum'),
       Revenue=('Total_Revenue_EUR', 'sum')
   ).to_string()

   # Write formatted receipt
   receipt = f"""
   ============================================
   DAILY RECONCILIATION RECEIPT
   ============================================
   Report Date:       {summary['Report_Date']}
   Generated At:      {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
   --------------------------------------------
   Total Trades:      {summary['Total_Trades']}
   Total Volume:      {summary['Total_Volume_MWh']:,.2f} MWh
   Total Revenue:     €{summary['Total_Revenue_EUR']:,.2f}
   Avg Price:         €{summary['Avg_Price_EUR_MWh']:.2f}/MWh
   --------------------------------------------
   Compliance: {summary['Compliant_Count']} Compliant | {summary['Under_Review_Count']} Under Review
   --------------------------------------------
   REGIONAL BREAKDOWN:
   {region_summary}
   ============================================
   """

   with open('data/processed/Reconciliation_Receipt.txt', 'w') as f:
       f.write(receipt)

   print(receipt)
   ```

2. **Run the script**:
```powershell
// turbo
python scripts/daily_reconciliation.py
```

3. **Verify the receipt**:
```powershell
// turbo
Get-Content data/processed/Reconciliation_Receipt.txt
```

## Success Criteria
- `data/processed/Reconciliation_Receipt.txt` is created
- Receipt contains: date, trade count, volume, revenue, compliance breakdown, and per-region summary
- Numbers are formatted with commas and 2 decimal places
