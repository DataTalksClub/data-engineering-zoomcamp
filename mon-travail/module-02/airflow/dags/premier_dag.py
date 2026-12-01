from datetime import datetime

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import dag, task


@dag(
    dag_id="premier_dag",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["module-02"],
)
def premier_dag():
    dire_bonjour = BashOperator(
        task_id="dire_bonjour",
        bash_command="echo 'Bonjour depuis Airflow' && date",
    )

    @task
    def compter():
        total = sum(range(10))
        print(f"La somme vaut {total}")
        return total

    dire_bonjour >> compter()


premier_dag()