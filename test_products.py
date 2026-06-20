import pytest
from models import Product, StockAvgPrice, OutOfStockMax

@pytest.mark.parametrize(
    "db_model",
    [
        (
            "SELECT * FROM products WHERE price > (SELECT AVG(price) FROM products);", 
            "all", 
            Product
        )
    ],
    indirect=True
)
def test_products_above_avg_price(db_model):
    # Код внутри теста ДОЛЖЕН иметь отступ (4 пробела)
    assert len(db_model) > 0
    for product in db_model:
        assert product.price > 0 


@pytest.mark.parametrize(
    "db_model",
    [
        (
            "SELECT in_stock, AVG(price) as avg_price FROM products GROUP BY in_stock;", 
            "all", 
            StockAvgPrice
        )
    ],
    indirect=True
)
def test_avg_price_by_stock(db_model):
    assert len(db_model) == 2 
    stock_statuses = [group.in_stock for group in db_model]
    assert True in stock_statuses
    assert False in stock_statuses


@pytest.mark.parametrize(
    "db_model",
    [
        (
            """
            SELECT name, price 
            FROM products 
            WHERE price = (SELECT MAX(price) FROM products WHERE in_stock = false) 
              AND in_stock = false;
            """, 
            "one", 
            OutOfStockMax
        )
    ],
    indirect=True
)
def test_max_price_out_of_stock(db_model):
    assert db_model.price > 0
    assert isinstance(db_model.name, str)