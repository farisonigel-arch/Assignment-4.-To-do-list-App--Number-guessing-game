def to_do_list():
    tasks = []

    while True:
        print("\nTo-Do List App")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Completed")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            task = input("Enter task: ").strip()
            tasks.append({"title": task, "done": False})
            print(f"Task '{task}' has been added!")

        elif choice == "2":
            if tasks:
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, 1):
                    status = "✔" if task["done"] else "○"
                    print(f"{i}. [{status}] {task['title']}")
            else:
                print("No tasks available.")

        elif choice == "3":
            task_num = int(input("Enter task number to delete: ").strip())
            if 0 < task_num <= len(tasks):
                removed = tasks.pop(task_num - 1)
                print(f"Task '{removed['title']}' has been deleted!")
            else:
                print("Invalid task number.")

        elif choice == "4":
            task_num = int(input("Enter task number to complete: ").strip()) 
            if 0 < task_num <= len(tasks):
                tasks[task_num - 1]["done"] = True
                print(f"Task '{tasks[task_num - 1]['title']}' marked as completed!")
            else:
                print("Invalid task number.")

        elif choice == "5":
            print("Goodbye!")
            break

to_do_list()