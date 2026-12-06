import sqlite3

def setup_database():
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            completed BOOLEAN NOT NULL DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

def main():
    # 1. Call the database setup first
    setup_database() 
    
    # 2. Then print the menu
    print("Welcome to my Task Tracker!")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Exit")

if __name__ == "__main__":
    main()