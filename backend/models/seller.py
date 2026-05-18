from sqlalchemy import Column, Integer, String

from backend.database import Base


class Seller(Base):
    __tablename__ = "sellers"

    id = Column(Integer, primary_key=True, index=True)

    seller_id = Column(String, unique=True, nullable=False)

    seller_city = Column(String, nullable=True)

    seller_state = Column(String, nullable=True)

    seller_performance = Column(String, default="medium")

    def __repr__(self):
        return (
            f"<Seller(seller_id={self.seller_id}, "
            f"city={self.seller_city})>"
        )