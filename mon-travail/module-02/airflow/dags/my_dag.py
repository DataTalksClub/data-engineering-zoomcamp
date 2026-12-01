#first dag btw
from airflow.sdk import dag , task
from datetime import datetime

@dag(start_date=datetime(2026, 11, 27), schedule="@daily")
def my_dag():

    @task
    def model_ML_a():
        return 1

    @task
    def model_ML_b():
        return 2
       
    @task
    def model_ML_c():
        return 3

    @task.branch 
    def choose_best_model(accuracies):
        if max(accuracies) > 2:
            return "accurate"
        return "inaccurate"

    @task.bash
    def accurate():
        return "echo 'accurate'"

    @task.bash
    def inaccurate():
        return "echo 'inaccurate'"


    accuracies =[model_ML_a() ,model_ML_b(),model_ML_c()]
    choose_best_model(accuracies) >> [accurate(), inaccurate()]
    

    

my_dag()