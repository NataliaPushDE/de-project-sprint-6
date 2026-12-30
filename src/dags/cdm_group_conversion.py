from datetime import datetime, timedelta

import vertica_python
from airflow import DAG
from airflow.operators.python import PythonOperator

from dwh_helpers import VERTICA_CONN, load_sql


def run_conversion():
    """Шаг 7.3. Считает конверсию и выводит результат в логи."""
    with vertica_python.connect(**VERTICA_CONN) as conn:
        cur = conn.cursor()
        cur.execute(load_sql("cdm_group_conversion.sql"))
        for row in cur.iterate():
            print(row)


with DAG(
    "cdm_group_conversion",
    default_args={
        "owner": "de-project",
        "retries": 2,
        "retry_delay": timedelta(minutes=5),
    },
    description="Расчёт конверсии в первое сообщение для 10 самых старых групп",
    schedule_interval=None,
    start_date=datetime(2022, 1, 1),
    catchup=False,
    max_active_runs=1,
    tags=["de-project", "cdm"],
) as dag:

    calc = PythonOperator(
        task_id="calc_group_conversion",
        python_callable=run_conversion,
    )
