from sqlalchemy import Column, Integer, String, Float

from backend.database import Base


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)

    order_id = Column(String, unique=True, nullable=False)

    customer_id = Column(String, nullable=False)

    order_status = Column(String, nullable=True)

    order_purchase_timestamp = Column(String, nullable=True)
    order_approved_at = Column(String, nullable=True)

    order_delivered_carrier_date = Column(String, nullable=True)
    order_delivered_customer_date = Column(String, nullable=True)

    order_estimated_delivery_date = Column(String, nullable=True)

    total_price = Column(Float, default=0.0)

    def __repr__(self):
        return (
            f"<Order(order_id={self.order_id}, "
            f"status={self.order_status})>"
        )