from task import Task

# Manages tasks and their statuses
class TaskManager:
    # Creates an empty task list and initializes the next task ID
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    # Creates a new task and adds it to the list
    def add_task(self, title, description=""):
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty.")

        task = Task(self.next_id, title, description)
        self.tasks.append(task)
        self.next_id += 1
        return task

    # Returns a copy of the task list
    def view_tasks(self):
        return self.tasks.copy()

    # Returns the total, completed, and pending task counts
    def get_task_summary(self):
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task.completed)
        pending = total - completed

        # Calculate the percentage of completed tasks
        completion_rate = (completed / total * 100) if total > 0 else 0.0

        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "completion_rate": completion_rate
        }

    # Finds a task using its ID
    def get_task(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                return task
        return None

    # Updates a task's title or description
    def update_task(self, task_id, title=None, description=None):
        task = self.get_task(task_id)

        if task is None:
            raise ValueError("Task not found.")

        if title is not None and not title.strip():
            raise ValueError("Task title cannot be empty.")

        task.update(title, description)
        return task

    # Marks a task as completed
    def complete_task(self, task_id):
        task = self.get_task(task_id)

        if task is None:
            raise ValueError("Task not found.")

        task.mark_completed()
        return task

    # Removes a task from the list
    def delete_task(self, task_id):
        task = self.get_task(task_id)

        if task is None:
            raise ValueError("Task not found.")

        self.tasks.remove(task)
        return task