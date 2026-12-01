#jfw f
import os

import pandas as pd
from sqlalchemy import URL, create_engine

AIRPORTS_URL = (
    "https://raw.githubusercontent.com/datasets/airport-codes/"
    "47bcc2220351d78dfbf66a9f45e83baed82a7b35/data/airport-codes.csv"
)

DTYPE = {
    "ident": "string",
    "type": "string",
    "name": "string",
    "elevation_ft": "Int64",
    "continent": "string",
    "iso_country": "string",
    "iso_region": "string",
    "municipality": "string",
    "icao_code": "string",
    "iata_code": "string",
    "gps_code": "string",
    "local_code": "string",
    "coordinates": "string",
}


def main():
    df = pd.read_csv(
        AIRPORTS_URL,
        dtype=DTYPE,
        keep_default_na=False,
        na_values={"elevation_ft": [""]},
    )
    source_row_count = len(df)

    # Dans le CSV, coordinates est ordonné latitude, longitude.
    coordinates = (
        df["coordinates"]
        .str.split(",", n=1, expand=True)
        .reindex(columns=[0, 1])
    )
    df["latitude"] = pd.to_numeric(coordinates[0].str.strip(), errors="coerce")
    df["longitude"] = pd.to_numeric(coordinates[1].str.strip(), errors="coerce")
    df["elevation_m"] = (
        pd.to_numeric(df["elevation_ft"], errors="coerce") * 0.3048
    )

    if len(df) != source_row_count:
        raise RuntimeError("Le nombre de lignes a changé pendant le traitement.")

    database_url = URL.create(
        "postgresql+psycopg",
        username=os.getenv("PGUSER", "dez"),
        password=os.getenv("PGPASSWORD", "dez"),
        host=os.getenv("PGHOST", "pgdatabase"),
        port=int(os.getenv("PGPORT", "5432")),
        database=os.getenv("PGDATABASE", "airports"),
    )
    engine = create_engine(database_url)

    try:
        df.to_sql(
            "airports",
            con=engine,
            if_exists="replace",
            index=False,
            chunksize=10_000,
        )

        with engine.connect() as connection:
            loaded_count = connection.exec_driver_sql(
                "SELECT COUNT(*) FROM airports"
            ).scalar_one()

        if loaded_count != source_row_count:
            raise RuntimeError(
                f"{loaded_count} lignes chargées au lieu de "
                f"{source_row_count}."
            )

        print(f"{loaded_count:,} lignes chargées dans la table airports.")
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()