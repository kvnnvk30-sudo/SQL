DROP TABLE IF EXISTS products;

CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price NUMERIC(10, 2) NOT NULL,
    in_stock BOOLEAN NOT NULL,
    category VARCHAR(50)
);

INSERT INTO products (name, price, in_stock, category) VALUES
    ('Ноутбук', 1200.00, true, 'электроника'),
    ('Смартфон', 800.00, true, 'электроника'),
    ('Пицца', 15.50, true, 'еда'),
    ('Бургер', 8.00, false, 'еда'),
    ('Футболка', 25.00, true, 'одежда'),
    ('Джинсы', 50.00, false, 'одежда'),
    ('Наушники', 150.00, false, 'электроника');