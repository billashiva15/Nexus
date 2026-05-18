from pathlib import Path
import pandas as pd


class CSVLoader:
    def __init__(self, raw_data_path: str = "data/raw_csv"):
        self.raw_data_path = Path(raw_data_path)

    def load_csv(self, filename: str) -> pd.DataFrame:
        file_path = self.raw_data_path / filename

        if not file_path.exists():
            raise FileNotFoundError(f"CSV file not found: {file_path}")

        return pd.read_csv(file_path)

    def load_olist_data(self) -> dict[str, pd.DataFrame]:
        files = {
            "customers": "olist_customers_dataset.csv",
            "orders": "olist_orders_dataset.csv",
            "order_items": "olist_order_items_dataset.csv",
            "payments": "olist_order_payments_dataset.csv",
            "reviews": "olist_order_reviews_dataset.csv",
            "products": "olist_products_dataset.csv",
            "sellers": "olist_sellers_dataset.csv",
            "geolocation": "olist_geolocation_dataset.csv",
            "category_translation": "product_category_name_translation.csv",
        }

        data = {}

        for key, filename in files.items():
            data[key] = self.load_csv(filename)

        return data