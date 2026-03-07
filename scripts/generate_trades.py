import pandas as pd
import numpy as np
import random
import os

# ==========================================
# SETUP PATHS (Universal for Windows/Mac)
# ==========================================
# Get the folder where this script lives, then go up one level to Project Root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Define Input and Output paths
RAW_DATA_PATH = os.path.join(BASE_DIR, 'data', 'raw', 'T1.csv')
OUTPUT_PATH = os.path.join(BASE_DIR, 'data', 'processed', 'energy_trades.csv')

print(f"📂 Looking for raw data at: {RAW_DATA_PATH}")

# ==========================================
# 1. LOAD PHYSICAL DATA (The "Turbines")
# ==========================================
if not os.path.exists(RAW_DATA_PATH):
    print("❌ ERROR: T1.csv not found.")
    print("Please ensure you moved the Kaggle file to 'data/raw/T1.csv'")
    exit()

print("✅ Found T1.csv. Loading...")
df_turbine = pd.read_csv(RAW_DATA_PATH)

# Convert the Date/Time column to actual Python datetime objects
# The Kaggle dataset format is "dd MM yyyy HH:mm"
df_turbine['Date/Time'] = pd.to_datetime(df_turbine['Date/Time'], format='%d %m %Y %H:%M')

# Extract unique dates. We want to simulate trades for every day the turbine was active.
dates = df_turbine['Date/Time'].dt.date.unique()
print(f"📅 Extracted {len(dates)} unique trading days from sensor logs.")

# ==========================================
# 2. SIMULATE TRADING (The "ETRM System")
# ==========================================
print("🔄 Simulating commercial trade logs...")

# Business Logic Definitions
clients = ['Iberdrola', 'RWE', 'Enel', 'Vattenfall', 'Orsted', 'E.ON']
regions = ['EU-North (Sweden)', 'EU-Central (Germany)', 'EU-South (Italy)', 'EU-West (France)']
compliance_statuses = ['Compliant', 'Compliant', 'Compliant', 'Missing Documentation', 'Under Review']

trades = []

for date in dates:
    # Randomize volume of trades per day (e.g., 20 to 50 trades a day)
    num_trades = random.randint(20, 50) 
    
    for _ in range(num_trades):
        region = random.choice(regions)
        
        # Regulatory Logic: "North" is Zone A (Strict), others are Zone B (Standard)
        zone = "Zone-A" if "North" in region else "Zone-B"
        
        trade_entry = {
            'Trade_ID': f"TRD-{random.randint(100000, 999999)}",
            'Trade_Date': date,
            'Client_Name': random.choice(clients),
            'Region': region,
            'Regulatory_Zone': zone,
            'Compliance_Status': random.choice(compliance_statuses),
            'Volume_MWh': round(random.uniform(10, 500), 2),  # Random deal size
            'Price_EUR_MWh': round(random.uniform(30, 180), 2) # Random spot price
        }
        trades.append(trade_entry)

# ==========================================
# 3. EXPORT DATA
# ==========================================
df_trades = pd.DataFrame(trades)
df_trades.to_csv(OUTPUT_PATH, index=False)

print("------------------------------------------------")
print(f"✅ SUCCESS: Generated {len(df_trades)} commercial trade records.")
print(f"📂 File saved to: {OUTPUT_PATH}")
print("------------------------------------------------")