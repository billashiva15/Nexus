import pandas as pd


class DataTransformer:
    def create_sales_master(self, data: dict[str, pd.DataFrame]) -> pd.DataFrame:
        orders = data["orders"]
        order_items = data["order_items"]
        products = data["products"]
        payments = data["payments"]

        sales = order_items.merge(orders, on="order_id", how="left")
        sales = sales.merge(products, on="product_id", how="left")

        payment_summary = (
            payments.groupby("order_id")["payment_value"]
            .sum()
            .reset_index()
            .rename(columns={"payment_value": "total_payment"})
        )

        sales = sales.merge(payment_summary, on="order_id", how="left")

        sales["total_price"] = sales["price"] + sales["freight_value"]

        return sales

    def create_customer_master(self, data: dict[str, pd.DataFrame]) -> pd.DataFrame:
        customers = data["customers"]
        orders = data["orders"]
        reviews = data["reviews"]

        customer_master = orders.merge(customers, on="customer_id", how="left")
        customer_master = customer_master.merge(
            reviews[["order_id", "review_score"]],
            on="order_id",
            how="left",
        )

        return customer_master

    def create_inventory_master(self, data: dict[str, pd.DataFrame]) -> pd.DataFrame:
        order_items = data["order_items"]
        products = data["products"]
        sellers = data["sellers"]

        inventory = order_items.merge(products, on="product_id", how="left")
        inventory = inventory.merge(sellers, on="seller_id", how="left")

        return inventory

    def create_finance_master(self, data: dict[str, pd.DataFrame]) -> pd.DataFrame:
        payments = data["payments"]
        orders = data["orders"]

        finance = payments.merge(orders, on="order_id", how="left")

        return finance

    def create_support_master(self, data: dict[str, pd.DataFrame]) -> pd.DataFrame:
        reviews = data["reviews"]
        orders = data["orders"]
        customers = data["customers"]

        support = reviews.merge(orders, on="order_id", how="left")
        support = support.merge(customers, on="customer_id", how="left")

        return support

    def transform_all(self, data: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
        return {
            "sales_master": self.create_sales_master(data),
            "customer_master": self.create_customer_master(data),
            "inventory_master": self.create_inventory_master(data),
            "finance_master": self.create_finance_master(data),
            "support_master": self.create_support_master(data),
        }