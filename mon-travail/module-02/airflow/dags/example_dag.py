from datetime import datetime

from airflow.sdk import dag, task


@dag(
    start_date=datetime(2026, 11, 28),
    schedule="@daily",
    catchup=False,
)
def exemple_dag():

    @task
    def lancer_ntb_bronze():
        return "done"

    @task
    def lancer_ntb_silver():
        return "done"

    @task
    def lancer_ntb_gold():
        return "done"

    @task.branch
    def final(situations):
        if situations == ["done", "done", "done"]:
            return "KPI1"

        return "KPI2"

    @task.bash
    def KPI1():
        return "echo 'KPI1: 13K'"

    @task.bash
    def KPI2():
        return "echo 'KPI2: 0'"

    situations = [
        lancer_ntb_bronze(),
        lancer_ntb_silver(),
        lancer_ntb_gold()
    ]

    final(situations) >> [KPI1(), KPI2()]



exemple_dag()