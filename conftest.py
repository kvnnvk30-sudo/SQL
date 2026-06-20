import pytest
import psycopg2
from psycopg2.extras import RealDictCursor

DB_DSN = "Your password here"  # Замените на вашу строку подключения к БД

@pytest.fixture(scope="session")
def db_connection():
    # 1. Подключаемся
    conn = psycopg2.connect(DB_DSN, cursor_factory=RealDictCursor)
    conn.autocommit = True
    with conn.cursor() as cur:
        with open("init_db.sql", "r", encoding="utf-8") as f:
            cur.execute(f.read())
    conn.autocommit = False
    yield conn
    conn.close()
@pytest.fixture
def db_cursor(db_connection):
    with db_connection.cursor() as cur:
        yield cur
    db_connection.rollback()

@pytest.fixture
def db_model(request, db_cursor):
    query, mode, model_class = request.param
    db_cursor.execute(query)
    parsers = {
        "one": lambda: model_class(**db_cursor.fetchone()),
        "all": lambda: [model_class(**row) for row in db_cursor.fetchall()]
    }    
    return parsers[mode]()