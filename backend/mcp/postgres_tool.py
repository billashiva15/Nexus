import pandas as pd
from sqlalchemy import create_engine, text

from backend.config import get_settings

settings = get_settings()


class PostgresTool:
    """
    SQL tool for PostgreSQL or SQLite.
    """

    def __init__(self):
        self.database_url = settings.DATABASE_URL
        self.engine = create_engine(
            self.database_url,
            connect_args={"check_same_thread": False}
            if self.database_url.startswith("sqlite")
            else {},
        )

    def query(
        self,
        sql: str,
    ) -> list[dict]:
        safe_sql = sql.strip().lower()

        if not safe_sql.startswith("select"):
            return [
                {
                    "error": "Only SELECT queries are allowed from MCP SQL tool."
                }
            ]

        with self.engine.connect() as connection:
            result = connection.execute(text(sql))
            rows = [dict(row._mapping) for row in result]

        return rows

    def preview_table(
        self,
        table_name: str,
        limit: int = 10,
    ) -> list[dict]:
        sql = f"SELECT * FROM {table_name} LIMIT {limit}"
        return self.query(sql)