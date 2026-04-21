import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent.parent / 'database.db'
SQL_PATH = Path(__file__).parent.parent.parent / 'init_db.sql'

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        with open(SQL_PATH, 'r', encoding='utf-8') as f:
            sql_script = f.read()
        conn.executescript(sql_script)
        print('Base de datos inicializada.')

if __name__ == "__main__":
    init_db()
