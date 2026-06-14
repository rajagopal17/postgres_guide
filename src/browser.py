from src.db import get_connection


def list_tables(dbname: str) -> list[str]:
    conn = get_connection(dbname)
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public' AND table_type = 'BASE TABLE'
            ORDER BY table_name;
            """
        )
        tables = [row[0] for row in cur.fetchall()]
    conn.close()
    return tables


def list_columns(dbname: str, table: str) -> list[dict]:
    conn = get_connection(dbname)
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT column_name, data_type, udt_name, is_nullable
            FROM information_schema.columns
            WHERE table_schema = 'public' AND table_name = %s
            ORDER BY ordinal_position;
            """,
            (table,),
        )
        cols = [
            {"name": r[0], "type": r[2] if r[1] == "USER-DEFINED" else r[1], "nullable": r[3]}
            for r in cur.fetchall()
        ]
    conn.close()
    return cols


def list_indexes(dbname: str, table: str) -> list[dict]:
    conn = get_connection(dbname)
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT
                i.relname AS index_name,
                ix.indisunique AS is_unique,
                ix.indisprimary AS is_primary,
                array_agg(a.attname ORDER BY k.n) AS columns
            FROM
                pg_class t
                JOIN pg_index ix ON t.oid = ix.indrelid
                JOIN pg_class i ON i.oid = ix.indexrelid
                JOIN pg_namespace ns ON t.relnamespace = ns.oid
                JOIN LATERAL unnest(ix.indkey) WITH ORDINALITY AS k(attnum, n) ON true
                JOIN pg_attribute a ON a.attrelid = t.oid AND a.attnum = k.attnum
            WHERE
                ns.nspname = 'public'
                AND t.relname = %s
            GROUP BY i.relname, ix.indisunique, ix.indisprimary
            ORDER BY i.relname;
            """,
            (table,),
        )
        indexes = [
            {
                "name": r[0],
                "unique": r[1],
                "primary": r[2],
                "columns": r[3],
            }
            for r in cur.fetchall()
        ]
    conn.close()
    return indexes


def list_vector_columns(dbname: str, table: str) -> list[str]:
    """Return column names whose type is 'vector' (pgvector)."""
    cols = list_columns(dbname, table)
    return [c["name"] for c in cols if c["type"] == "vector"]
