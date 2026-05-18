from pathlib import Path

from backend.etl.csv_loader import CSVLoader
from backend.etl.data_cleaner import DataCleaner
from backend.etl.transform import DataTransformer
from backend.etl.feature_engineering import FeatureEngineer
from backend.etl.load_to_postgres import PostgresLoader


class ETLPipeline:
    def __init__(
        self,
        raw_data_path: str = "data/raw_csv",
        processed_data_path: str = "data/processed",
    ):
        self.raw_data_path = raw_data_path
        self.processed_data_path = Path(processed_data_path)

        self.loader = CSVLoader(raw_data_path)
        self.cleaner = DataCleaner()
        self.transformer = DataTransformer()
        self.feature_engineer = FeatureEngineer()
        self.db_loader = PostgresLoader()

    def run(self) -> None:
        print("Starting Nexus ETL Pipeline...")

        print("Loading raw Olist CSV files...")
        raw_data = self.loader.load_olist_data()
        print("Raw data loaded successfully.")

        print("Cleaning data...")
        cleaned_data = self.cleaner.clean_all(raw_data)
        print("Data cleaned successfully.")

        print("Transforming data...")
        processed_data = self.transformer.transform_all(cleaned_data)
        print("Data transformed successfully.")

        print("Applying feature engineering...")
        processed_data = self.feature_engineer.apply_features(processed_data)
        print("Feature engineering completed.")

        print("Saving processed CSV files...")
        self.processed_data_path.mkdir(parents=True, exist_ok=True)

        for name, df in processed_data.items():
            output_path = self.processed_data_path / f"{name}.csv"
            df.to_csv(output_path, index=False)
            print(f"Saved: {output_path} | Rows: {len(df)}")

        print("Loading processed data into database...")
        self.db_loader.load_all(processed_data)

        print("ETL Pipeline completed successfully.")


if __name__ == "__main__":
    pipeline = ETLPipeline()
    pipeline.run()