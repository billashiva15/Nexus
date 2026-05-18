from sqlalchemy import Column, Integer, String, Float

from backend.database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)

    order_id = Column(String, nullable=False)

    payment_sequential = Column(Integer, default=1)

    payment_type = Column(String, nullable=True)

    payment_installments = Column(Integer, default=1)

    payment_value = Column(Float, default=0.0)

    transaction_risk = Column(String, default="low")

    def __repr__(self):
        return (
            f"<Payment(order_id={self.order_id}, "
            f"payment_value={self.payment_value})>"
        )