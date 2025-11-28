import sqlite3

def init_db():
    conn = sqlite3.connect("sales.db")
    cursor = conn.cursor()
    
    # Create Tables
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY, 
                name TEXT, 
                state TEXT,
                signup_date TEXT
            )
        """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders(
            id INTEGER PRIMARY KEY, 
            user_id INTEGER, 
            amount REAL, 
            date TEXT, 
            FOREIGN KEY(user_id) REFERENCES users(id)
            )
        """)
    
    # Seed Data
    users = [
        (1, "Alice", "CA", "2023-01-01"),
        (2, "Bob", "TX", "2023-02-15"),
        (3, "Charlie", "NY", "2023-03-10"),
        (4, "Diana", "CA", "2023-05-20"),
        (5, "Evan", "TX", "2023-06-05")
    ]
    
    orders = [
        (101, 1, 500.00, "2023-01-05"), # Alice (CA)
        (102, 1, 200.00, "2023-01-10"), # Alice (CA)
        (103, 2, 1000.00, "2023-02-20"), # Bob (TX)
        (104, 3, 300.00, "2023-03-15"), # Charlie (NY)
        (105, 4, 150.00, "2023-05-25"), # Diana (CA)
        (106, 5, 1200.00, "2023-06-10") # Evan (TX)
    ]
    
    cursor.executemany("INSERT OR IGNORE INTO users VALUES (?, ?, ?, ?)", users)
    cursor.executemany("INSERT OR IGNORE INTO orders VALUES (?, ?, ?, ?)", orders)
    
    conn.commit()
    conn.close()
    
if __name__ == "__main__":
    init_db()