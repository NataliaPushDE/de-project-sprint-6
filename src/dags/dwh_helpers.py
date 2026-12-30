import os
from pathlib import Path

import boto3
import vertica_python

# --- S3 (данные из урока) ---
AWS_ACCESS_KEY_ID = "YCAJEiyNFq4wiOe_eMCMCXmQP"
AWS_SECRET_ACCESS_KEY = "YCP1e96y4QI8OmcB4Eaf4q0nMHwhmtvGbDTgBeqS"
S3_ENDPOINT = "https://storage.yandexcloud.net"
S3_BUCKET = "sprint6"

# --- Vertica ---
# Логин Vertica одновременно задаёт префикс схем: <логин>__STAGING и <логин>__DWH.
VERTICA_USER = os.getenv("VERTICA_USER", "vt26113042ea6f")
VERTICA_CONN = {
    "host": os.getenv("VERTICA_HOST", "vertica.data-engineer.education-services.ru"),
    "port": int(os.getenv("VERTICA_PORT", "5433")),
    "user": VERTICA_USER,
    "password": os.getenv("VERTICA_PASSWORD", "a860a1828b284e4197f1e05c39083b9e"),
    "database": "dwh",
    "autocommit": True,
}

SQL_DIR = Path(__file__).resolve().parent.parent / "sql"


def load_sql(name):
    """Читает SQL-файл и подставляет префикс схемы вместо MY__."""
    sql = (SQL_DIR / name).read_text(encoding="utf-8")
    return sql.replace("MY__", f"{VERTICA_USER}__")


def get_s3_client():
    session = boto3.session.Session()
    return session.client(
        service_name="s3",
        endpoint_url=S3_ENDPOINT,
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    )


def download_group_log():
    """Шаг 1. Скачивает group_log.csv из S3 в папку /data."""
    get_s3_client().download_file(
        Bucket=S3_BUCKET,
        Key="group_log.csv",
        Filename="/data/group_log.csv",
    )
