from sqlalchemy import Column, Integer, String, Float

from backend.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    product_id = Column(String, unique=True, nullable=False)

    product_category_name = Column(String, nullable=True)

    product_name_length = Column(Integer, default=0)

    product_description_length = Column(Integer, default=0)

    product_photos_qty = Column(Integer, default=0)

    product_weight_g = Column(Float, default=0.0)

    product_length_cm = Column(Float, default=0.0)
    product_height_cm = Column(Float, default=0.0)
    product_width_cm = Column(Float, default=0.0)

    stock_risk = Column(String, default="low")

    def __repr__(self):
        return (
            f"<Product(product_id={self.product_id}, "
            f"category={self.product_category_name})>"
        )