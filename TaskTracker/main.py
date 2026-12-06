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

def add_task(description):
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (description) VALUES (?)", (description,))
    conn.commit()
    conn.close()
    print(f"✅ Task '{description}' added successfully!")

def view_tasks():
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute("SELECT id, description, completed FROM tasks")
    tasks = cursor.fetchall()
    
    if not tasks:
        print("\nYour task list is empty!")
    else:
        print("\n--- Your Tasks ---")
        for task in tasks:
            # task[2] is the completed status (0 or 1)
            status = "✓" if task[2] else " " 
            print(f"[{status}] {task[0]}. {task[1]}")
        print("------------------")
    conn.close()

def main():
    setup_database() 
    
    while True:
        print("\nWelcome to my Task Tracker!")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Exit")
        
        choice = input("Choose an option (1-3): ")
        
        if choice == '1':
            desc = input("Enter task description: ")
            add_task(desc)
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            print("Goodbye!")
            break # This breaks out of the while loop and closes the program
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()