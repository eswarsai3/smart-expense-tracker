import sqlite3

conn = sqlite3.connect("expenses.db", check_same_thread=False)
c = conn.cursor()

def create_tables():
    c.execute("""
    CREATE TABLE IF NOT EXISTS expenses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        amount REAL,
        category TEXT,
        note TEXT,
        date TEXT
    )
    """)
    conn.commit()

def add_expense(amount, category, note, date):
    c.execute("INSERT INTO expenses VALUES(NULL,?,?,?,?)",
              (amount, category, note, date))
    conn.commit()

def get_expenses():
    return c.execute("SELECT * FROM expenses").fetchall()

def delete_expense(id):
    c.execute("DELETE FROM expenses WHERE id=?", (id,))
    conn.commit()
