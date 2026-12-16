import sqlite3

def create_database():
    conn = sqlite3.connect('test.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            grade INTEGER
        )
    ''')
    
    cursor.execute("INSERT OR IGNORE INTO students (id, name, grade) VALUES (1, 'Alice', 95)")
    cursor.execute("INSERT OR IGNORE INTO students (id, name, grade) VALUES (2, 'Bob', 87)")
    
    conn.commit()
    return conn

def query_students(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE grade > ?", (90,))
    results = cursor.fetchall()
    
    for row in results:
        print(f"ID: {row[0]}, Name: {row[1]}, Grade: {row[2]}")

if __name__ == "__main__":
    conn = create_database()
    query_students(conn)
    conn.close()
