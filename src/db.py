import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

_DEFAULT = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", 5434)),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", ""),
    "dbname": os.getenv("DB_NAME", "postgres"),
}


def get_connection(dbname: str | None = None) -> psycopg2.extensions.connection:
    params = {**_DEFAULT, "dbname": dbname or _DEFAULT["dbname"]}
    return psycopg2.connect(**params)


def list_databases() -> list[str]:
    conn = get_connection()
    conn.autocommit = True
    with conn.cursor() as cur:
        cur.execute(
            "SELECT datname FROM pg_database WHERE datistemplate = false ORDER BY datname;"
        )
        dbs = [row[0] for row in cur.fetchall()]
    conn.close()
    return dbs
