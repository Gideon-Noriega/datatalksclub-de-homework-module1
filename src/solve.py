import pandas as pd
from sqlalchemy import create_engine

# Database connection
engine = create_engine('postgresql://postgres:postgres@db:5432/ny_taxi')

# Load parquet file
df = pd.read_parquet('green_tripdata_2025-11.parquet')
df.to_sql('green_taxi_trips', engine, if_exists='replace', index=False, chunksize=10000)
print(f"Loaded {len(df)} trips")

# Load zones
zones = pd.read_csv('taxi_zone_lookup.csv')
zones.to_sql('taxi_zones', engine, if_exists='replace', index=False)
print(f"Loaded {len(zones)} zones")

# Question 3: Trips <= 1 mile
q3 = """
SELECT COUNT(*) 
FROM green_taxi_trips 
WHERE lpep_pickup_datetime >= '2025-11-01' 
  AND lpep_pickup_datetime < '2025-12-01'
  AND trip_distance <= 1;
"""
print(f"\nQ3: {pd.read_sql(q3, engine).iloc[0, 0]}")

# Question 4: Longest trip day
q4 = """
SELECT DATE(lpep_pickup_datetime) as pickup_day, MAX(trip_distance) as max_distance
FROM green_taxi_trips 
WHERE trip_distance < 100
GROUP BY DATE(lpep_pickup_datetime)
ORDER BY max_distance DESC
LIMIT 1;
"""
print(f"\nQ4: {pd.read_sql(q4, engine).iloc[0, 0]}")

# Question 5: Biggest pickup zone on Nov 18
q5 = """
SELECT z."Zone", SUM(t.total_amount) as total
FROM green_taxi_trips t
JOIN taxi_zones z ON t."PULocationID" = z."LocationID"
WHERE DATE(t.lpep_pickup_datetime) = '2025-11-18'
GROUP BY z."Zone"
ORDER BY total DESC
LIMIT 1;
"""
print(f"\nQ5: {pd.read_sql(q5, engine).iloc[0, 0]}")

# Question 6: Largest tip from East Harlem North
q6 = """
SELECT dz."Zone", MAX(t.tip_amount) as max_tip
FROM green_taxi_trips t
JOIN taxi_zones pz ON t."PULocationID" = pz."LocationID"
JOIN taxi_zones dz ON t."DOLocationID" = dz."LocationID"
WHERE pz."Zone" = 'East Harlem North'
  AND t.lpep_pickup_datetime >= '2025-11-01'
  AND t.lpep_pickup_datetime < '2025-12-01'
GROUP BY dz."Zone"
ORDER BY max_tip DESC
LIMIT 1;
"""
print(f"\nQ6: {pd.read_sql(q6, engine).iloc[0, 0]}")
