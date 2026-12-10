
# TO-DO LIST APPLICATION IN PYTHON

tasks = []

def add_task():
    task = input("Enter your task: ")
    tasks.append({"task": task, "completed": False})
    print("Task added successfully!")

def view_tasks():
    if len(tasks) == 0:
        print("Your task list is empty!")
    else:
        print("\n------ YOUR TASKS ------")
        for i, task in enumerate(tasks, start=1):
            status = "Completed" if task["completed"] else "Pending"
            print(f"{i}. {task['task']} - {status}")

def update_task():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
        num = int(input("Enter task number to update: "))

        if 1 <= num <= len(tasks):
            new_task = input("Enter new task: ")
            tasks[num - 1]["task"] = new_task
            print("Task updated successfully!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")

def delete_task():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
        num = int(input("Enter task number to delete: "))

        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print("Task deleted:", removed["task"])
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")

def complete_task():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
        num = int(input("Enter task number to complete: "))

        if 1 <= num <= len(tasks):
            tasks[num - 1]["completed"] = True
            print("Task marked as completed!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")

# MAIN PROGRAM

while True:
    print("\n================================")
    print("       TO-DO LIST APPLICATION")
    print("================================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        update_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        complete_task()

    elif choice == "6":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice! Please select 1-6.")
