"""New Todo-List"""
class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False

    def mark_completed(self):
        self.completed = True

    def mark_pending(self):
        self.completed = False

    def __str__(self):
        status = "✓ done" if self.completed else "✗ pending"
        return f"{self.title} [{status}]"


class ToDoList:                       # renamed class to conventional style
    def __init__(self):
        self.tasks = []

    def add_task(self):
        title = input("Enter your task: ")
        self.tasks.append(Task(title))
        print("Added!!")

    def view_tasks(self, grouped=False):
        if not self.tasks:
            print("No tasks added")
            return False

        if grouped:
            print("\nPENDING TASKS:")
            for i, t in enumerate(self.tasks, start=1):
                if not t.completed:            # use 'completed' attribute
                    print(f"{i}. {t}")

            print("\nDONE TASKS:")
            for i, t in enumerate(self.tasks, start=1):
                if t.completed:
                    print(f"{i}. {t}")

        else:
            for i, t in enumerate(self.tasks, start=1):
                print(f"{i}. {t}")
        return True

    def mark_task_done(self):
        if not self.view_tasks():               # call the function!
            return
        try:
            num = int(input("Which task to mark as done? "))
            self.tasks[num - 1].mark_completed()   # call the method correctly
            print(f"Task '{self.tasks[num - 1].title}' is now marked as done!!")
        except (ValueError, IndexError):
            print("Invalid input!")

    def undo_done(self):
        if not self.view_tasks():
            return
        try:
            num = int(input("Which task to mark as pending? "))
            self.tasks[num - 1].mark_pending()
            print(f"Task '{self.tasks[num - 1].title}' marked pending!")
        except (ValueError, IndexError):
            print("Invalid input!")

    def delete_task(self):
        if not self.tasks:
            print("No tasks to delete.")
            return
        try:
            num = int(input("Which task to delete? "))
            removed = self.tasks.pop(num - 1)
            print(f"Removed task: {removed.title}")
        except (ValueError, IndexError):
            print("Invalid input")

    def edit_task(self):
        if not self.tasks:
            print("No tasks to edit.")
            return
        try:
            num = int(input("Enter task number to edit: "))
            new_title = input("New task title: ")
            self.tasks[num - 1].title = new_title
            print("Task updated!")
        except (ValueError, IndexError):
            print("Invalid input")

    def start(self):
        while True:
            print("\n--- TODO MENU ---")
            print("1. Add task")
            print("2. View tasks")
            print("3. View grouped tasks (pending first)")
            print("4. Mark task as done")
            print("5. Undo done (make pending)")
            print("6. Edit task")
            print("7. Delete task")
            print("8. Exit")

            choice = input(">>> ")

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.view_tasks(grouped=True)
            elif choice == "4":
                self.mark_task_done()
            elif choice == "5":
                self.undo_done()
            elif choice == "6":
                self.edit_task()
            elif choice == "7":
                self.delete_task()
            elif choice == "8":
                print("Goodbye!")
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    ToDoList().start()
