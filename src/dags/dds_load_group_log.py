from datetime import datetime, timedelta

import vertica_python
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.trigger_dagrun import TriggerDagRunOperator

from dwh_helpers import VERTICA_CONN, load_sql

DEFAULT_ARGS = {
    "owner": "de-project",
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}


def run_sql(name):
    """Выполняет SQL-файл, разбивая его на отдельные стейтменты по ';'."""
    with vertica_python.connect(**VERTICA_CONN) as conn:
        cur = conn.cursor()
        for statement in load_sql(name).split(";"):
            statement = statement.strip()
            if statement:
                cur.execute(statement)


with DAG(
    "dds_load_group_log",
    default_args=DEFAULT_ARGS,
    description="Создаёт и наполняет таблицу связи и сателлит в DWH",
    schedule_interval=None,
    start_date=datetime(2022, 1, 1),
    catchup=False,
    max_active_runs=1,
    tags=["de-project", "dds"],
) as dag:

    create_link = PythonOperator(
        task_id="create_l_user_group_activity",
        python_callable=run_sql,
        op_kwargs={"name": "dds_create_l_user_group_activity.sql"},
    )
    migrate_link = PythonOperator(
        task_id="migrate_l_user_group_activity",
        python_callable=run_sql,
        op_kwargs={"name": "dds_migrate_l_user_group_activity.sql"},
    )
    create_satellite = PythonOperator(
        task_id="create_s_auth_history",
        python_callable=run_sql,
        op_kwargs={"name": "dds_create_s_auth_history.sql"},
    )
    migrate_satellite = PythonOperator(
        task_id="migrate_s_auth_history",
        python_callable=run_sql,
        op_kwargs={"name": "dds_migrate_s_auth_history.sql"},
    )
    trigger_cdm = TriggerDagRunOperator(
        task_id="trigger_cdm_group_conversion",
        trigger_dag_id="cdm_group_conversion",
        wait_for_completion=False,
    )

    create_link >> migrate_link >> create_satellite >> migrate_satellite >> trigger_cdm
