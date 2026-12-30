from datetime import datetime, timedelta

import vertica_python
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.trigger_dagrun import TriggerDagRunOperator

from dwh_helpers import VERTICA_CONN, VERTICA_USER, download_group_log, load_sql

DEFAULT_ARGS = {
    "owner": "de-project",
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}


def load_group_log():
    """Шаги 2-3. Создаёт таблицу в STAGING и загружает group_log.csv из /data."""
    table = f"{VERTICA_USER}__STAGING.group_log"
    with vertica_python.connect(**VERTICA_CONN) as conn:
        cur = conn.cursor()
        cur.execute(load_sql("stg_create_group_log.sql"))
        cur.execute(f"TRUNCATE TABLE {table}")
        with open("/data/group_log.csv", "rb") as f:
            cur.copy(
                f"COPY {table} (group_id, user_id, user_id_from, event, datetime) "
                "FROM STDIN DELIMITER ',' SKIP 1",
                f,
            )


with DAG(
    "stg_load_group_log",
    default_args=DEFAULT_ARGS,
    description="Скачивает group_log.csv из S3 и загружает в STAGING",
    schedule_interval=None,
    start_date=datetime(2022, 1, 1),
    catchup=False,
    max_active_runs=1,
    tags=["de-project", "stg"],
) as dag:

    download = PythonOperator(
        task_id="download_group_log_from_s3",
        python_callable=download_group_log,
    )
    load = PythonOperator(
        task_id="load_group_log_to_vertica",
        python_callable=load_group_log,
    )
    trigger_dds = TriggerDagRunOperator(
        task_id="trigger_dds_load_group_log",
        trigger_dag_id="dds_load_group_log",
        wait_for_completion=False,
    )

    download >> load >> trigger_dds
