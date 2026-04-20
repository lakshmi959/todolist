import json
import os

FILE = "tasks.json"

# ---------------------------
# Load tasks from file
# ---------------------------
def load_tasks():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                return json.load(f)
        except:
            return []
    return []

# ---------------------------
# Save tasks to file
# ---------------------------
def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# ---------------------------
# Add new task
# ---------------------------
def add_task(tasks):
    task_name = input("Enter task: ")
    
    task = {
        "id": len(tasks) + 1,
        "task": task_name,
        "done": False
    }
    
    tasks.append(task)
    save_tasks(tasks)
    print("✅ Task added successfully!")

# ---------------------------
# View all tasks
# ---------------------------
def view_tasks(tasks):
    if not tasks:
        print("📭 No tasks found!")
        return
    
    print("\n📋 Your Tasks:")
    for t in tasks:
        status = "✔ Done" if t["done"] else "✘ Pending"
        print(f'{t["id"]}. {t["task"]} [{status}]')

# ---------------------------
# Delete a task
# ---------------------------
def delete_task(tasks):
    try:
        task_id = int(input("Enter task ID to delete: "))
        
        found = False
        for t in tasks:
            if t["id"] == task_id:
                tasks.remove(t)
                found = True
                break
        
        if found:
            save_tasks(tasks)
            print("🗑 Task deleted successfully!")
        else:
            print("❌ Task not found!")
    
    except:
        print("⚠ Invalid input!")

# ---------------------------
# Mark task as done
# ---------------------------
def mark_done(tasks):
    try:
        task_id = int(input("Enter task ID to mark done: "))
        
        found = False
        for t in tasks:
            if t["id"] == task_id:
                t["done"] = True
                found = True
                break
        
        if found:
            save_tasks(tasks)
            print("✅ Task marked as done!")
        else:
            print("❌ Task not found!")
    
    except:
        print("⚠ Invalid input!")

# ---------------------------
# Menu system
# ---------------------------
def menu():
    tasks = load_tasks()
    
    while True:
        print("\n==============================")
        print("📝 TO-DO LIST MANAGER")
        print("==============================")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task Done")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("⚠ Invalid choice! Please try again.")

# ---------------------------
# Run program
# ---------------------------
if __name__ == "__main__":
    menu()