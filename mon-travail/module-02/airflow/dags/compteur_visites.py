from datetime import datetime

from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task


@dag(
    dag_id="compteur_visites",
    schedule="@daily",
    start_date=datetime(2023, 1, 1),
    catchup=False,
)
def compteur_visites_dag():
    creer_table = SQLExecuteQueryOperator(
        task_id="creer_table",
        conn_id="ny_taxi",
        sql="CREATE TABLE IF NOT EXISTS visites (moment TIMESTAMP, source TEXT);",
    )

    ajouter_visite = SQLExecuteQueryOperator(
        task_id="ajouter_visite",
        conn_id="ny_taxi",
        sql="INSERT INTO visites (moment, source) VALUES (NOW(), 'airflow');",
    )

    @task
    def compter():
        hook = PostgresHook(postgres_conn_id="ny_taxi")
        result = hook.get_first("SELECT COUNT(*) FROM visites;")
        count = result[0] if result else 0
        print(f"Nombre de visites : {count}")
        return count

    creer_table >> ajouter_visite >> compter()



compteur_visites_dag()
