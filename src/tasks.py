import datetime

class Task:
    """Represents a task in a to-do list. <-- this is a class docstring.
    """

    def __init__(self, title: str, date_due: datetime.datetime):
        """Creates a new task. <-- this is a method docstring.

        Args:
            title (str): Title of the task.
            date_due (datetime.datetime): Due date of the task.
        """
        self.title = title
        self.date_created = datetime.datetime.now()
        self.completed = False
        self.date_due = date_due

    def change_title(self, new_title: str) -> None:
        """Changes the title of the task.

        Args:
            new_title (str): New title of the task.
        """
        self.title = new_title

    def change_date_due(self, date_due: datetime.datetime) -> None:
        """Changes the due date of the task.

        Args:
            date_due (datetime.datetime): New due date of the task.
        """
        self.date_due = date_due

    def mark_completed(self) -> None:
        """Marks the task as completed."""

        self.completed = True

    def __str__(self) -> str:
        return f"{self.title} (created: {self.date_created}, due: {self.date_due}, completed: {self.completed})"
    


class RecurringTask(Task):
    """Represents a recurring task in a to-do list.

    Args:
        Task (Task): The task to be repeated.
    """

    def __init__(self, title: str, date_due: datetime.datetime, interval: datetime.timedelta):
        """Creates a new recurring task.

        Args:
            title (str): Title of the task.
            date_due (datetime.datetime): Due date of the task.
            interval (datetime.timedelta): Interval between each repetition.
        """
        super().__init__(title, date_due)
        self.interval = interval
        self.completed_dates : list[datetime.datetime] = []
    
    def _compute_next_due_date(self) -> datetime.datetime:
        """Computes the next due date of the task.

        Returns:
            datetime.datetime: The next due date of the task.
        """
        return self.date_due + self.interval

    def mark_completed(self) -> None:
        """Marks the task as completed."""
        self.completed_dates.append(datetime.datetime.now())
        self.date_due = self._compute_next_due_date()
    
    def __str__(self) -> str:
        return f"{self.title} - Recurring (created: {self.date_created}, due: {self.date_due}, completed: {self.completed_dates}, interval: {self.interval})"


class PriorityTask(Task):
    """Represents a task with a priority level.

    Args:
        Task (Task): The task to add priority to.
    """

    PRIORITY_MAP: dict[int, str] = {1: "low", 2: "medium", 3: "high"}

    def __init__(self, title: str, date_due: datetime.datetime, priority: int):
        """Creates a new priority task.

        Args:
            title (str): Title of the task.
            date_due (datetime.datetime): Due date of the task.
            priority (int): Priority level (1, 2, or 3).
        
        Raises:
            ValueError: If priority is not 1, 2, or 3.
        """
        super().__init__(title, date_due)
        if priority not in self.PRIORITY_MAP:
            raise ValueError("Priority must be 1, 2, or 3")
        self._priority = priority

    @property
    def priority(self) -> int:
        """Gets the priority level."""
        return self._priority

    @priority.setter
    def priority(self, value: int) -> None:
        """Sets the priority level.

        Args:
            value (int): Priority level (1, 2, or 3).
        
        Raises:
            ValueError: If priority is not 1, 2, or 3.
        """
        if value not in self.PRIORITY_MAP:
            raise ValueError("Priority must be 1, 2, or 3")
        self._priority = value

    def get_priority_string(self) -> str:
        """Returns the priority as a string.

        Returns:
            str: Priority string ('low', 'medium', or 'high').
        """
        return self.PRIORITY_MAP[self._priority]

    def __str__(self) -> str:
        return f"{self.title} (created: {self.date_created}, due: {self.date_due}, completed: {self.completed}, priority: {self.get_priority_string()})"


class TaskFactory:
    """Factory class for creating Task and RecurringTask objects."""

    @staticmethod
    def create_task(title: str, date_due: datetime.datetime) -> Task:
        """Creates a regular task.

        Args:
            title (str): Title of the task.
            date_due (datetime.datetime): Due date of the task.

        Returns:
            Task: A new Task object.
        """
        return Task(title, date_due)

    @staticmethod
    def create_recurring_task(title: str, date_due: datetime.datetime, interval_days: int) -> RecurringTask:
        """Creates a recurring task.

        Args:
            title (str): Title of the task.
            date_due (datetime.datetime): Due date of the task.
            interval_days (int): Interval between repetitions in days.

        Returns:
            RecurringTask: A new RecurringTask object.
        """
        return RecurringTask(title, date_due, datetime.timedelta(days=interval_days))

    @staticmethod
    def create_priority_task(title: str, date_due: datetime.datetime, priority: int) -> PriorityTask:
        """Creates a priority task.

        Args:
            title (str): Title of the task.
            date_due (datetime.datetime): Due date of the task.
            priority (int): Priority level (1, 2, or 3).

        Returns:
            PriorityTask: A new PriorityTask object.
        
        Raises:
            ValueError: If priority is not 1, 2, or 3.
        """
        return PriorityTask(title, date_due, priority)



