# File to store tasks
tasks_file = "tasks.txt"


# Load tasks from file
def load_tasks():
    try:
        with open(tasks_file, "r") as f:
            tasks = [line.strip() for line in f.readlines()]
            return tasks
    except FileNotFoundError:
        return []


# Save tasks to file
def save_tasks(tasks):
    with open(tasks_file, "w") as f:
        for task in tasks:
            f.write(task + "\n")


# Display menu
def menu():
    print("\n==== TASK MANAGER ====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")
    return input("Choose an option: ")


# Main program
tasks = load_tasks()

while True:
    choice = menu()

    if choice == "1":
        task = input("Enter new task: ")
        tasks.append(task)
        save_tasks(tasks)
        print("Task added!")

    elif choice == "2":
        print("\nYour Tasks:")
        if not tasks:
            print("No tasks added yet.")
        else:
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")

    elif choice == "3":
        print("\nWhich task do you want to delete?")
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")

        try:
            delete_index = int(input("Enter task number: ")) - 1
            if 0 <= delete_index < len(tasks):
                removed = tasks.pop(delete_index)
                save_tasks(tasks)
                print(f"Removed: {removed}")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option! Try again.")
