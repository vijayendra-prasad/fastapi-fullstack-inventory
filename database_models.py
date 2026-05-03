from sqlalchemy import Column, Integer, String, Float

from database import Base




class Products(Base):
    __tablename__ = "products"

    name = Column(String)
    price = Column(Float)
    description = Column(String)
    quantity = Column(Integer)
    id = Column(Integer, primary_key=True, index=True)