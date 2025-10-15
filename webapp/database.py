import sqlite3
from typing import List, Dict

DB_PATH = "webapp/products.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            image TEXT NOT NULL,
            ozon_link TEXT NOT NULL,
            wildberries_link TEXT NOT NULL
        )
    """)
    # Таблица пользователей бота
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS users
                   (
                       id          INTEGER PRIMARY KEY AUTOINCREMENT,
                       telegram_id INTEGER UNIQUE NOT NULL,
                       username    TEXT,
                       first_name  TEXT,
                       last_name   TEXT,
                       joined_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                       is_admin BOOLEAN NOT NULL DEFAULT FALSE
                   )
                   """)
    conn.commit()
    conn.close()

#Miniapp

def add_product(name: str, image: str, ozon_link: str, wildberries_link: str):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO products (name, image, ozon_link, wildberries_link) VALUES (?, ?, ?, ?)",
        (name, image, ozon_link, wildberries_link)
    )
    conn.commit()
    conn.close()


def get_products() -> List[Dict]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def delete_product(product_id: int):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
    conn.commit()
    conn.close()


# Telegram bot

def add_user(telegram_id: int, username: str = None, first_name: str = None, last_name: str = None, is_admin: bool = False):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT OR IGNORE INTO users (telegram_id, username, first_name, last_name, is_admin)
        VALUES (?, ?, ?, ?, ?)
    """, (telegram_id, username, first_name, last_name, is_admin))
    conn.commit()
    conn.close()

def get_user(telegram_id: int) -> Dict:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE telegram_id = ?", (telegram_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def get_all_users() -> List:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()
    conn.close()
    return [row[1] for row in rows]

def set_admin(telegram_id: int, is_admin: bool = True):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET is_admin = ? WHERE telegram_id = ?", (is_admin, telegram_id))
    conn.commit()
    conn.close()