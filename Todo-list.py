class Task:
    def __init__(self,title):
        self.title = title
    def __str__(self):
        return self.title

class ToDoList:
    def __init__(self):
        self.tasks = []

    def add_task(self,title):
        task = Task(title)
        self.tasks.append(task)
        print(f"Task {title} added successfully.")

    def show_tasks(self):
        if len(self.tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:" )
            for i,task in enumerate(self.tasks,start=1):
                print(f"{i}. {task}")

    def remove_task(self,index):
        if index >= 0 and index < len(self.tasks):
            removed = self.tasks.pop(index)
            print(f"Task {removed} removed successfully.")
        else:
            print("Invaild Task Number.")

def main():
    todo = ToDoList()

    while True:
        print("\n--- TO-DO LIST MENU ---")
        print("1. Add Task")
        print("2. View Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")
        if choice == "1":
            title = input("Enter a new task : ")
            todo.add_task(title)
        elif choice == "2":
            todo.show_tasks()
        elif choice == "3":
            todo.show_tasks()
            if len(todo.tasks) == 0:
                continue
            num = input("Enter task number to remove : ")
            if num.isdigit():
                num = int(num) - 1
                todo.remove_task(num)
            else:
                print("Please enter valid number.")
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid Choice. Please Enter (1-4).")

if __name__ == "__main__":
    main()