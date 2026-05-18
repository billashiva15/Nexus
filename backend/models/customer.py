from sqlalchemy import Column, Integer, String

from backend.database import Base


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(String, unique=True, nullable=False)
    customer_unique_id = Column(String, nullable=False)

    customer_city = Column(String, nullable=True)
    customer_state = Column(String, nullable=True)

    customer_segment = Column(String, default="regular")

    def __repr__(self):
        return (
            f"<Customer(customer_id={self.customer_id}, "
            f"city={self.customer_city})>"
        )