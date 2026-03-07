---
description: Create database schema, load data, and write analytical SQL queries
---

# SQL Data Engineering Workflow

Inspired by: [lixx21/ETL_Energy_Consumption](https://github.com/lixx21/ETL_Energy_Consumption) (Python + PostgreSQL ETL patterns)

## Prerequisites
- PostgreSQL installed and running locally
- `psycopg2-binary` installed in venv
- Both CSV files exist: `data/raw/T1.csv` and `data/processed/energy_trades.csv`

## Steps

### Part A: Schema Definition

1. **Create `sql/schema.sql`** with 4 tables:

```sql
-- Clients dimension table
CREATE TABLE clients (
    client_id SERIAL PRIMARY KEY,
    client_name VARCHAR(100) UNIQUE NOT NULL
);

-- Regions dimension table
CREATE TABLE regions (
    region_id SERIAL PRIMARY KEY,
    region_name VARCHAR(50) UNIQUE NOT NULL,
    regulatory_zone VARCHAR(10) NOT NULL
);

-- Turbine sensor readings (fact table)
CREATE TABLE turbine_readings (
    reading_id SERIAL PRIMARY KEY,
    date_time TIMESTAMP NOT NULL,
    active_power_kw FLOAT,
    wind_speed_ms FLOAT,
    theoretical_power_kwh FLOAT,
    wind_direction_deg FLOAT
);

-- Energy trades (fact table)
CREATE TABLE trades (
    trade_id VARCHAR(20) PRIMARY KEY,
    trade_date DATE NOT NULL,
    client_id INT REFERENCES clients(client_id),
    region_id INT REFERENCES regions(region_id),
    commodity VARCHAR(20),
    volume_mwh FLOAT,
    price_eur_mwh FLOAT,
    total_revenue_eur FLOAT,
    compliance_status VARCHAR(20)
);
```

### Part B: Data Loading

2. **Create `scripts/load_db.py`** that:
   - Connects to PostgreSQL `energy_db`
   - Runs `sql/schema.sql` to create tables
   - Reads both CSVs with pandas
   - Extracts unique clients and regions into dimension tables
   - Bulk-inserts readings and trades using `executemany` or `copy_from`

3. **Run the loader**:
```powershell
python scripts/load_db.py
```

### Part C: Analytical Queries

4. **Create `sql/analytical_queries.sql`** with two key queries:

   **Query A — Running Trade Totals (Window Functions):**
   ```sql
   SELECT
       trade_date,
       c.client_name,
       r.region_name,
       volume_mwh,
       SUM(volume_mwh) OVER (
           PARTITION BY c.client_name, r.region_name
           ORDER BY trade_date
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_total_mwh
   FROM trades t
   JOIN clients c ON t.client_id = c.client_id
   JOIN regions r ON t.region_id = r.region_id
   ORDER BY c.client_name, trade_date;
   ```

   **Query B — Sensor Gap Detection (LAG):**
   ```sql
   SELECT
       date_time,
       active_power_kw,
       LAG(date_time) OVER (ORDER BY date_time) AS prev_reading,
       EXTRACT(EPOCH FROM (date_time - LAG(date_time) OVER (ORDER BY date_time))) / 60
           AS gap_minutes
   FROM turbine_readings
   HAVING gap_minutes > 10
   ORDER BY gap_minutes DESC;
   ```

5. **Test queries** by executing them against the loaded database.

## Success Criteria
- All 4 tables created in `energy_db`
- Data loaded without errors
- Query A returns running totals partitioned by client + region
- Query B identifies sensor outage gaps > 10 minutes
