from sqlalchemy import create_engine
import pandas as pd

from backend.config import get_settings

settings = get_settings()


class PostgresLoader:
    def __init__(self, database_url: str | None = None):
        self.database_url = database_url or settings.DATABASE_URL
        self.engine = create_engine(
            self.database_url,
            connect_args={"check_same_thread": False}
            if self.database_url.startswith("sqlite")
            else {},
        )

    def load_dataframe(
        self,
        df: pd.DataFrame,
        table_name: str,
        if_exists: str = "replace",
    ) -> None:
        df.to_sql(
            table_name,
            self.engine,
            if_exists=if_exists,
            index=False,
        )

    def load_all(self, processed_data: dict[str, pd.DataFrame]) -> None:
        for table_name, df in processed_data.items():
            self.load_dataframe(df, table_name)
            print(f"Loaded table: {table_name} | Rows: {len(df)}")