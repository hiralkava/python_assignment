# Simple To-Do List Application

tasks = []

while True:
    print("\n===== TO-DO LIST MENU =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    # View tasks
    if choice == "1":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

    # Add task
    elif choice == "2":
        new_task = input("Enter a new task: ").strip()

        if new_task == "":
            print("Task cannot be empty.")
        else:
            tasks.append(new_task)
            print("Task added successfully!")

    # Remove task
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to remove.")
        else:
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

            try:
                remove_index = int(input("Enter task number to remove: "))
                removed_task = tasks.pop(remove_index - 1)
                print(f"Removed task: {removed_task}")

            except ValueError:
                print("Please enter a valid number.")

            except IndexError:
                print("Task number does not exist.")

    # Exit program
    elif choice == "4":
        print("Exiting To-Do List App...")
        break

    # Invalid option
    else:
        print("Invalid choice. Please enter 1-4.")