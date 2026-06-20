from pydantic import BaseModel
from decimal import Decimal
from typing import Optional

# Модель для полного товара
class Product(BaseModel):
    id: int
    name: str
    price: Decimal
    in_stock: bool
    category: Optional[str] = None

# Модели для конкретных SQL-запросов
class AvgPrice(BaseModel):
    avg_price: Decimal

class StockCount(BaseModel):
    in_stock: bool
    count: int

class MinMaxPrice(BaseModel):
    min_price: Decimal
    max_price: Decimal

class StockAvgPrice(BaseModel):
    in_stock: bool
    avg_price: Decimal

class OutOfStockMax(BaseModel):
    name: str
    price: Decimal

class CategoryAvgPrice(BaseModel):
    category: str
    avg_price: Decimal