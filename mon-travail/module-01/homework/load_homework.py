import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg://root:root@localhost:5432/ny_taxi")

# Le Parquet garde les types : les dates sont déjà des dates
trips = pd.read_parquet("green_tripdata_2025-11.parquet")
trips.to_sql(name="green_trips_2025_11", con=engine, if_exists="replace", index=False)
print(len(trips), "trajets chargés")

zones = pd.read_csv("taxi_zone_lookup.csv")
zones.to_sql(name="zones", con=engine, if_exists="replace", index=False)
print(len(zones), "zones chargées")