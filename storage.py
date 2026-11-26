import json
import os

from task import Task

# Saves and loads tasks using JSON
class TaskStorage:
    # Specifies the JSON filename
    def __init__(self, filename="tasks.json"):
        self.filename = filename

    # Converts tasks into dictionaries and writes them to a JSON file
    def save_tasks(self, tasks):
        data = [task.to_dict() for task in tasks]

        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    # Reads the JSON file and converts saved data back into Task objects
    def load_tasks(self):
        if not os.path.exists(self.filename):
            return []

        with open(self.filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        return [Task.from_dict(item) for item in data]