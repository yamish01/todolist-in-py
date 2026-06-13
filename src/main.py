from tasklist import TaskList # Importing TaskList class from tasklist module
from tasks import TaskFactory # Importing TaskFactory class from tasks module
from dao import TaskCsvDAO # Importing TaskCsvDAO class from dao module
import datetime# Importing datetime module for handling date and time operations


class CommandLineUI:
    """User interface class for handling command-line input and output."""

    def __init__(self, controller: 'TaskManagerController'):
        """Initializes the UI with a controller.

        Args:
            controller (TaskManagerController): The controller for business logic.
        """
        self.controller = controller

    def _print_menu(self) -> None:
        """Prints the main menu."""
        print("To-Do List Manager")
        print("1. Add a task")
        print("2. Add a priority task")
        print("3. View tasks")
        print("4. Remove a task")
        print("5. Edit a task")
        print("6. Complete a task")
        print("7. Import tasks")
        print("8. Export tasks")
        print("q. Quit")

    def run(self) -> None:
        """Runs the main application loop."""
        while True:
            self._print_menu()
            choice = input("Enter your choice: ")

            if choice == "1":
                self._handle_add_task()
            elif choice == "2":
                self._handle_add_priority_task()
            elif choice == "3":
                self._handle_view_tasks()
            elif choice == "4":
                self._handle_remove_task()
            elif choice == "5":
                self._handle_edit_task()
            elif choice == "6":
                self._handle_complete_task()
            elif choice == "7":
                self._handle_import_tasks()
            elif choice == "8":
                self._handle_export_tasks()
            elif choice == "q":
                break
            else:
                print("Invalid choice. Please try again.")

    def _handle_add_task(self) -> None:
        """Handles adding a new task."""
        title = input("Enter a task: ")
        input_date = input("Enter a due date (YYYY-MM-DD): ")
        date_object = datetime.datetime.strptime(input_date, "%Y-%m-%d")

        recurring = input("Is this a recurring task? (y/n): ")
        if recurring == "y":
            interval = int(input("Enter the interval between each repetition (days): "))
            self.controller.add_task(title, date_object, is_recurring=True, interval_days=interval)
        else:
            self.controller.add_task(title, date_object)

    def _handle_add_priority_task(self) -> None:
        """Handles adding a priority task."""
        title = input("Enter a task: ")
        input_date = input("Enter a due date (YYYY-MM-DD): ")
        date_object = datetime.datetime.strptime(input_date, "%Y-%m-%d")

        while True:
            try:
                priority = int(input("Enter priority (1=low, 2=medium, 3=high): "))
                if priority not in {1, 2, 3}:
                    print("Priority must be 1, 2, or 3. Try again.")
                    continue
                break
            except ValueError:
                print("Please enter a valid integer (1, 2, or 3).")

        self.controller.add_task(title, date_object, is_priority=True, priority=priority)

    def _handle_view_tasks(self) -> None:
        """Handles viewing all tasks."""
        self.controller.view_tasks()

    def _handle_remove_task(self) -> None:
        """Handles removing a task."""
        ix = int(input("Enter the index of the task to remove: "))
        try:
            self.controller.get_task(ix)
            self.controller.remove_task(ix)
            print("Task removed successfully!")
        except IndexError:
            print("Invalid index. Please enter a valid task index.")

    def _handle_edit_task(self) -> None:
        """Handles editing a task."""
        ix = int(input("Enter the index of the task to edit: "))
        choice = input("What would you like to edit? (title/due date): ")

        try:
            self.controller.get_task(ix)
        except IndexError:
            print("Invalid index.")
            return

        if choice == "title":
            title = input("Enter a new title: ")
            self.controller.edit_task_title(ix, title)
        elif choice == "due date":
            input_date = input("Enter a new due date (YYYY-MM-DD): ")
            date_object = datetime.datetime.strptime(input_date, "%Y-%m-%d")
            self.controller.edit_task_due_date(ix, date_object)
        else:
            print("Invalid choice.")

    def _handle_complete_task(self) -> None:
        """Handles completing a task."""
        ix = int(input("Enter the index of the task to complete: "))

        try:
            self.controller.get_task(ix)
        except IndexError:
            print("Invalid index.")
            return

        self.controller.complete_task(ix)

    def _handle_import_tasks(self) -> None:
        """Handles importing tasks from a file."""
        task_path = input("Enter the path to the task file: ")
        self.controller.import_tasks(task_path)

    def _handle_export_tasks(self) -> None:
        """Handles exporting tasks to a file."""
        task_path = input("Enter the path to save the task file: ")
        self.controller.export_tasks(task_path)


class TaskManagerController:
    """Controller class that handles the business logic for task management."""

    def __init__(self, owner: str):
        """Initializes the controller with a task list.

        Args:
            owner (str): Owner of the task list.
        """
        self.task_list = TaskList(owner)
        self.factory = TaskFactory()

    def add_task(self, title: str, date_due: datetime.datetime, is_recurring: bool = False, interval_days: int = 0, is_priority: bool = False, priority: int = 2) -> None:
        """Adds a task to the task list.

        Args:
            title (str): Title of the task.
            date_due (datetime.datetime): Due date of the task.
            is_recurring (bool): Whether the task is recurring.
            interval_days (int): Interval for recurring tasks in days.
            is_priority (bool): Whether the task is a priority task.
            priority (int): Priority level (1, 2, or 3).
        """
        if is_priority:
            task = self.factory.create_priority_task(title, date_due, priority)
        elif is_recurring:
            task = self.factory.create_recurring_task(title, date_due, interval_days)
        else:
            task = self.factory.create_task(title, date_due)
        self.task_list.add_task(task)

    def view_tasks(self) -> None:
        """Returns the task list for viewing."""
        self.task_list.view_tasks()

    def remove_task(self, ix: int) -> None:
        """Removes a task from the task list.

        Args:
            ix (int): Index of the task to remove.
        """
        self.task_list.remove_task(ix)

    def get_task(self, ix: int):
        """Gets a task by index.

        Args:
            ix (int): Index of the task.

        Returns:
            Task: The task at the given index.
        """
        return self.task_list.get_task(ix)

    def edit_task_title(self, ix: int, new_title: str) -> None:
        """Edits the title of a task.

        Args:
            ix (int): Index of the task.
            new_title (str): New title for the task.
        """
        task = self.task_list.get_task(ix)
        task.change_title(new_title)

    def edit_task_due_date(self, ix: int, new_date: datetime.datetime) -> None:
        """Edits the due date of a task.

        Args:
            ix (int): Index of the task.
            new_date (datetime.datetime): New due date for the task.
        """
        task = self.task_list.get_task(ix)
        task.change_date_due(new_date)

    def complete_task(self, ix: int) -> None:
        """Marks a task as completed.

        Args:
            ix (int): Index of the task to complete.
        """
        task = self.task_list.get_task(ix)
        task.mark_completed()

    def import_tasks(self, file_path: str) -> None:
        """Imports tasks from a CSV file.

        Args:
            file_path (str): Path to the CSV file.
        """
        dao = TaskCsvDAO(file_path)
        tasks = dao.get_all_tasks()
        for task in tasks:
            self.task_list.add_task(task)

    def export_tasks(self, file_path: str) -> None:
        """Exports tasks to a CSV file.

        Args:
            file_path (str): Path to save the CSV file.
        """
        dao = TaskCsvDAO(file_path)
        dao.save_all_tasks(self.task_list.tasks)

    def get_task_count(self) -> int:
        """Returns the number of tasks in the list.

        Returns:
            int: Number of tasks.
        """
        return len(self.task_list.tasks)


def main() -> None:
    """Main entry point for the application."""
    controller = TaskManagerController("YOUR NAME")
    ui = CommandLineUI(controller)
    ui.run()


if __name__ == "__main__":
    main()

