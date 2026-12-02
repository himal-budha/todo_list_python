"""Add a new task.
  View all tasks.
  Mark a task as completed.
  Remove a task.
  Exit 
"""
tasks = []

# 1. Add Task to the lists
def add_task():
    task = input("Enter a new task: ")

    if not task.strip():
        print("Task cannot be empty!")
        return

    tasks.append({
        "name": task,
        "completed": False
    })

    print("Task added successfully!")


# 2. View Tasks available in the lists
def view_tasks():
    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n========== YOUR TASKS ==========")

    for i, task in enumerate(tasks, start=1):

        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        print(f"{i}. {task['name']} - {status}")

    print("================================")


# 3. Complete Task 
def complete_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to complete: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task completed successfully!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# 4. Remove Task from the lists
def remove_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to remove: "))

        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            print(f"Task '{removed['name']}' removed successfully!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# 5. Main menu program is added
def main():

    while True:

        print("\n========== TO-DO LIST APPLICATION ==========")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Remove Task")
        print("5. Exit")
        print("============================================")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            remove_task()

        elif choice == "5":
            print("\nThank you for using To-Do List!")
            break

        else:
            print("Invalid choice! Please select between 1 and 5.")


# Run the application
if __name__ == "__main__":
    main()
