import sqlite3

DB_NAME = "company.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")  # проверка внешних ключей
    return conn

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS departments (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            last_name     TEXT NOT NULL,
            first_name    TEXT NOT NULL,
            middle_name   TEXT,
            position      TEXT NOT NULL,
            age           INTEGER,
            department_id INTEGER,
            photo_path    TEXT,
            FOREIGN KEY (department_id)
                REFERENCES departments(id)
                ON DELETE SET NULL
        )
    """)
    conn.commit()
    conn.close()

def check_connection():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
    print("Таблицы:", [row[0] for row in cur.fetchall()])
    cur.execute("PRAGMA foreign_key_list(employees)")
    print("Внешний ключ:", cur.fetchall())
    conn.close()

if __name__ == "__main__":
    init_db()
    check_connection()
