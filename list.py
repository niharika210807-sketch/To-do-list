todo_list = []

while True:
    print("\n----- TO DO LIST -----")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter the task: ")
        todo_list.append(task)
        print("Task added successfully!")

    elif choice == "2":
        if len(todo_list) == 0:
            print("No tasks in the list.")
        else:
            print("\nYour Tasks:")
            count = 1
            for task in todo_list:
                print(str(count) + ". " + task)
                count = count + 1

    elif choice == "3":
        if len(todo_list) == 0:
            print("No tasks to remove.")
        else:
            print("\nTasks:")
            count = 1
            for task in todo_list:
                print(str(count) + ". " + task)
                count = count + 1

            number = int(input("Enter task number to remove: "))

            if number >= 1 and number <= len(todo_list):
                removed = todo_list.pop(number - 1)
                print("Removed:", removed)
            else:
                print("Invalid task number.")

    elif choice == "4":
        print("Thank you for using the To-Do List.")
        break

    else:
        print("Invalid choice. Please try again.")
