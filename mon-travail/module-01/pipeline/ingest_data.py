#!/usr/bin/env python
# coding: utf-8

import click
import pandas as pd
from sqlalchemy import create_engine
from tqdm.auto import tqdm

# Les colonnes de ce dictionnaire existent chez les jaunes ET chez les verts :
# il marche tel quel pour les deux couleurs.
dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}


@click.command()
# click.Choice refuse toute autre valeur que yellow ou green
@click.option('--color', type=click.Choice(['yellow', 'green']), default='yellow', help='Couleur des taxis : yellow ou green')
@click.option('--pg-user', default='root', help='PostgreSQL user')
@click.option('--pg-pass', default='root', help='PostgreSQL password')
@click.option('--pg-host', default='localhost', help='PostgreSQL host')
@click.option('--pg-port', default=5432, type=int, help='PostgreSQL port')
@click.option('--pg-db', default='ny_taxi', help='PostgreSQL database name')
@click.option('--year', default=2021, type=int, help='Year of the data')
# click.IntRange refuse 13 avant même que la fonction démarre
@click.option('--month', default=1, type=click.IntRange(1, 12), help='Mois des données, de 1 à 12')
# None par défaut : le nom de la table est choisi plus bas selon la couleur
@click.option('--target-table', default=None, help='Table cible (par défaut : <couleur>_taxi_trips)')
@click.option('--chunksize', default=100000, type=int, help='Chunk size for reading CSV')
def run(color, pg_user, pg_pass, pg_host, pg_port, pg_db, year, month, target_table, chunksize):
    """Ingest NYC taxi data into PostgreSQL database."""
    # La couleur choisit le dossier et le nom du fichier
    prefix = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download'
    url = f'{prefix}/{color}/{color}_tripdata_{year}-{month:02d}.csv.gz'

    # tpep_… chez les jaunes, lpep_… chez les verts
    letter = 't' if color == 'yellow' else 'l'
    parse_dates = [f'{letter}pep_pickup_datetime', f'{letter}pep_dropoff_datetime']
    target_table = target_table or f'{color}_taxi_trips'

    engine = create_engine(f'postgresql+psycopg://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}')

    df_iter = pd.read_csv(
        url,
        dtype=dtype,
        parse_dates=parse_dates,
        iterator=True,
        chunksize=chunksize,
    )

    first = True

    for df_chunk in tqdm(df_iter):
        if first:
            df_chunk.head(0).to_sql(
                name=target_table,
                con=engine,
                if_exists='replace'
            )
            first = False

        df_chunk.to_sql(
            name=target_table,
            con=engine,
            if_exists='append'
        )

if __name__ == '__main__':
    run()

    