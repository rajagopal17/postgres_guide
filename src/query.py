import psycopg2
from src.db import get_connection


def run_sql(dbname: str, sql: str) -> tuple[list[str], list[tuple]]:
    """Execute SQL and return (column_names, rows). Raises on error."""
    conn = get_connection(dbname)
    try:
        with conn.cursor() as cur:
            cur.execute(sql)
            if cur.description:
                columns = [desc[0] for desc in cur.description]
                rows = cur.fetchall()
            else:
                conn.commit()
                columns = ["status"]
                rows = [(f"{cur.rowcount} row(s) affected",)]
    finally:
        conn.close()
    return columns, rows
