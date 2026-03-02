---
name: energy_trading_hub_builder
description: Skill for executing and organizing the Renewable Energy Trading project steps.
---

# Energy Trading Project Implementation Skill

This skill represents the systematic approach to executing the Renewable Energy Trading & Asset Forecasting Hub project. It extends the core capabilities by defining the exact scripts, database configurations, and visualization rules required.

## Phase 1: Environment & Orchestration
1. **Initialize Workspace:**
   - Create directories: `data/raw/`, `data/processed/`, `sql/`, `scripts/`, `notebooks/`, `dashboard/`.
   - Ensure a Python virtual environment is active.
   - Install dependencies: `pandas`, `numpy`, `statsmodels`, `matplotlib`, `psycopg2-binary`, etc.

## Phase 2: Data Generation
1. **Raw Ingestion:** Place the downloaded `T1.csv` inside `data/raw/`.
2. **Synthetic Trading Extension:** 
   - Execute a Python script to scan the distinct dates inside `T1.csv`.
   - Procedurally generate 20-50 trades per day, appending metadata (Region, Zone, Compliance Status, Prices, Volumes).
   - Export this to `data/processed/energy_trades.csv`.

## Phase 3: SQL Data Engineering
1. **Schema Definition:**
   - Create tables `turbine_readings` and `trades` with appropriate primary keys.
2. **Data Logic Execution:**
   - Execute running total queries partitioning by `client_name` and `region`.
   - Calculate time diffs between readings to isolate sensor outage periods.

## Phase 4: Modeling & Automation
1. **SARIMAX Training:**
   - Resample data to a daily rhythm.
   - Fit `statsmodels.tsa.statespace.sarimax.SARIMAX` leveraging AR(1), Differencing(1), MA(1), and Weekly Seasonality.
   - Output summary frames to `power_forecast_7days.csv`.
2. **Batch Reporting:**
   - Simulate a daily chron-job by taking the latest `Trade_Date`, aggregating sums, and writing formatted text to a `Reconciliation_Receipt.txt`.

## Phase 5: BI Visualization
1. Configure Data Model relationships linking transaction files to a central `DateTable`.
2. Apply conditional formatting matrix tables based on 'Under Review' status.
3. Structure dashboards for multiple stakeholders: Commercial/Compliance vs. Engineering.
