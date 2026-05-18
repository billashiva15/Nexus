import pandas as pd


class DataCleaner:
    def clean_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        df = df.drop_duplicates()

        for column in df.columns:
            if df[column].dtype == "object":
                df[column] = df[column].fillna("unknown")
            else:
                df[column] = df[column].fillna(0)

        return df

    def clean_all(self, data: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
        cleaned_data = {}

        for name, df in data.items():
            cleaned_data[name] = self.clean_dataframe(df)

        return cleaned_data