import sqlite3
import pandas as pd

def setup_database():
    conn = sqlite3.connect('sales.db')
    cursor = conn.cursor()
    
    # Create realistic tables
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        signup_date DATE,
        country TEXT
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY,
        user_id INTEGER,
        amount REAL,
        order_date DATE,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    ''')
    
    # Seed with dummy data
    cursor.execute("INSERT OR IGNORE INTO users VALUES (1, 'Alice', '2023-01-01', 'USA')")
    cursor.execute("INSERT OR IGNORE INTO users VALUES (2, 'Bob', '2023-01-15', 'Canada')")
    cursor.execute("INSERT OR IGNORE INTO users VALUES (3, 'Charlie', '2023-02-10', 'USA')")
    
    cursor.execute("INSERT OR IGNORE INTO orders VALUES (101, 1, 100.50, '2023-01-02')")
    cursor.execute("INSERT OR IGNORE INTO orders VALUES (102, 1, 50.00, '2023-01-05')")
    cursor.execute("INSERT OR IGNORE INTO orders VALUES (103, 2, 200.00, '2023-01-20')")
    
    conn.commit()
    conn.close()

def execute_sql(query):
    # Executes SQL and returns results or Error message.
    conn = sqlite3.connect('sales.db')
    try:
        # A simple safety check to prevent deletions in this demo
        if "drop" in query.lower() or "delete" in query.lower():
            return None, "Safety Error: DELETE/DROP not allowed in training."
            
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df, None
    except Exception as e:
        conn.close()
        return None, str(e)

if __name__ == "__main__":
    setup_database()
    print("DONE: Database 'sales.db' created with tables: users, orders")
