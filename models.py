from sqlalchemy import Table, Column, Integer, String, Float, ForeignKey, column, inspect
from sqlalchemy.ext.declarative import declarative_base
from database import engine

Base = declarative_base()


class User(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True)
    email = Column(String)
    password = Column(String)


class Product(Base):
    __tablename__ = 'product'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Float)
    quantity = Column(Integer)


class ExpiringProduct(Product):

    expiration_date = Column(String)

    def __init__(self, name, price, quantity, expiration_date):
        super().__init__(name, price, quantity)
        self.expiration_date = expiration_date

class Inventory(Base):
    __tablename__ = 'inventory'
    id = Column(Integer, primary_key=True)
    products= column(Integer, ForeignKey('product.id'))
    def __init__(self, capacity, products ):
        self.capacity = capacity
        self.products = products

Base.metadata.create_all(engine)

inspector = inspect(engine)
print(inspector.get_table_names())