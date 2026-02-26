# db.py
import sqlite3

# --- Создаём базы данных финансовых расчётов ---
def init_db():
    conn = sqlite3.connect('bot.db')
    cur = conn.cursor()

    cur.execute('''
    CREATE TABLE IF NOT EXISTS users (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    telegram_id INTEGER UNIQUE,
    NAME TEXT,
    CATEGORY1 TEXT,
    CATEGORY2 TEXT,
    CATEGORY3 TEXT,
    expenses1 REAL,
    expenses2 REAL,
    expenses3 REAL
    )
    ''')

    conn.commit()
    return conn, cur






