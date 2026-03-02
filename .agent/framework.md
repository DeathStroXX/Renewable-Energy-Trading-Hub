# Renewable Energy Trading & Asset Forecasting Hub

## Overview
**Core Concept:** Act as a Data Analyst for a renewable energy trading desk. Consolidate academic knowledge (wind turbines) and corporate execution (energy markets) to build an end-to-end data architecture.

## Step 1: Data Acquisition
- **Wind Turbine SCADA Data:** Use Kaggle's "Wind Turbine Scada Dataset" (T1.csv). Contains timestamps, wind speed, and active power output.
- **Energy Market/Trading Data:** Synthetically generate trading data that includes `Client_Name`, `Region`, and `Regulatory_Zone` to act as an ETRM (Energy Trading and Risk Management) simulation.

## Step 2: Database & SQL Phase
- **Infrastructure:** Local PostgreSQL (or MySQL) database named `energy_db`.
- **Tables:** `Trades`, `Clients`, `Regions`, `Turbine_Readings`.
- **"Complex SQL" Proof:**
  - *Query A:* Window Functions to calculate a running total of trade volumes per region/client.
  - *Query B:* Lag/Window Functions to find missing data gaps (e.g., outages > 10 minutes) in the wind turbine sensor logs.

## Step 3: Python Data Science & Automation
- **Forecasting (SARIMA):** Build a model using `statsmodels` to predict the next 7 days of wind turbine power output based on seasonality. Output as a new CSV.
- **Automation (Trade Receipts):** Write a pandas script that groups daily trades, compiles total volumes/revenues, and exports a "Daily Reconciliation Receipt" text file.

## Step 4: Power BI Phase
Connect to the database and CSV outputs to build a two-page interactive dashboard.
- **Page 1: Commercial Trading & Compliance (ETRM View)**
  - Map Visual: Trade volumes plotted across EU regions.
  - Matrix/Table: Client, Commodity, and color-coded Regulatory Status (Compliant vs. Under Review).
  - DAX Measure: YTD (Year-to-Date) trade revenue.
- **Page 2: Asset Performance & Forecasting (Turbine View)**
  - Line Chart (Star Visual): Actual power generation appended with the 7-day SARIMA forecast line.
  - Scatter Plot: Wind Speed vs Active Power (sigmoid power curve relationship) to demonstrate physical data understanding.

## Technical Environment Setup
- **Virtual Environment:** Use `python -m venv venv`.
- **Directory Structure:**
  - `data/raw/` (for T1.csv)
  - `data/processed/` (for energy_trades.csv)
  - `scripts/` (for Python generation and automation scripts)
  - `sql/` (for DB setup schemas)
  - `notebooks/` (for SARIMA exploration)
  - `dashboard/` (for the Power BI `.pbix` file)
- **Version Control:** Git repository initialized, with a `.gitignore` to prevent uploading binaries and virtual environments.
