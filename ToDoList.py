class ToDoList:
    def __init__(self):
        self.tasks = []

    def add_task(self):
        task = input("Enter a new task: ")
        self.tasks.append(task)
        print(" Task added successfully!")

    def view_tasks(self):
        if not self.tasks:
            print(" No tasks available.")
        else:
            print("\n Your To-Do List:")
            for i, task in enumerate(self.tasks, start=1):
                print(f"{i}. {task}")

    def remove_task(self):
        self.view_tasks()
        if self.tasks:
            choice = int(input("Enter task number to remove: "))
            if 1 <= choice <= len(self.tasks):
                removed = self.tasks.pop(choice - 1)
                print(f" Task removed: {removed}")
            else:
                print("⚠ Invalid task number!")

    def menu(self):
        while True:
            print("\n--- TO-DO LIST MENU ---")
            print("1. Add Task")
            print("2. View Tasks")
            print("3. Remove Task")
            print("4. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.remove_task()
            elif choice == "4":
                print("👋 Exiting To-Do List App. Goodbye!")
                break
            else:
                print("⚠ Invalid choice! Try again.")


# Main Program
todo = ToDoList()
todo.menu()