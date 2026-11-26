# Represents an individual task
class Task:
    # Creates a task with an ID, title, description, and status
    def __init__(self, task_id, title, description="", completed=False):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.completed = completed

    # Changes a task's status to completed
    def mark_completed(self):
        self.completed = True 

    # Updates its title or description
    def update(self, title=None, description=None):
        if title is not None:
            self.title = title

        if description is not None:
            self.description = description

    # Converts the task into a dictionary for JSON storage
    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "completed": self. completed
        }        

    # Reconstructs a task from saved dictionary data
    @classmethod
    def from_dict(cls, data):
        return cls(
            task_id=data["task_id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False)
        )

    # Formats the task for display in the terminal
    def __str__(self):
        status = "Completed" if self.completed else "Pending"
        return f"[{self.task_id}] {self.title} - {status}"