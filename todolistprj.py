import json
from datetime import datetime

FILE_NAME = "todo_data.json"

def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(tasks):
    title = input("Enter task title: ")
    deadline = input("Enter deadline (YYYY-MM-DD): ")
    task = {
        "title": title,
        "deadline": deadline,
        "status": "Pending",
        "created_on": str(datetime.now())
    }
    tasks.append(task)
    save_tasks(tasks)

def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task['title']} | {task['deadline']} | {task['status']}")

def update_task(tasks):
    view_tasks(tasks)
    index = int(input("Select task number: ")) - 1
    if 0 <= index < len(tasks):
        tasks[index]["status"] = input("Enter status (Pending/In Progress/Completed): ")
        save_tasks(tasks)

def delete_task(tasks):
    view_tasks(tasks)
    index = int(input("Select task number to delete: ")) - 1
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)

def main():
    tasks = load_tasks()
    while True:
        print("\n1.Add Task\n2.View Tasks\n3.Update Task\n4.Delete Task\n5.Exit")
        choice = input("Choose option: ")
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            break

if __name__ == "__main__":
    main()

