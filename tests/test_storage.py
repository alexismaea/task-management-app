import json
import pytest

from task import Task
from storage import TaskStorage

def test_storage_initialization():
    # Test the default storage filename
    storage = TaskStorage()

    assert storage.filename == "tasks.json"

def test_storage_custom_filename(tmp_path):
    # Initializing storage with a custom filename
    filename = tmp_path / "custom_tasks.json"

    storage = TaskStorage(filename)

    assert storage.filename == filename 

def test_save_tasks(tmp_path):
    # Test saving tasks to a JSON file
    filename = tmp_path / "tasks.json"
    storage = TaskStorage(filename)

    tasks = [
        Task(1, "Study", "Review notes"),
        Task(2, "Homework", "Complete assignment")
    ]

    storage.save_tasks(tasks)

    assert filename.exists()

    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)

    assert len(data) == 2
    assert data[0]["title"] == "Study"
    assert data[1]["title"] == "Homework"

def test_save_empty_tasks(tmp_path):
    # Test saving an empty task list
    filename = tmp_path / "tasks.json"
    storage = TaskStorage(filename)

    storage.save_tasks([])

    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)

    assert data == []

def test_load_tasks(tmp_path):
    # Test loading tasks from an existing JSON file
    filename = tmp_path / "tasks.json"

    data = [
        {
            "task_id": 1,
            "title": "Study",
            "description": "Review notes",
            "completed": False
        },
        {
            "task_id": 2,
            "title": "Homework",
            "description": "Finish assignment",
            "completed": True
        }
    ]

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file)

    storage = TaskStorage(filename)
    tasks = storage.load_tasks()

    assert len(tasks) == 2 
    assert tasks[0].title == "Study"
    assert tasks[0].completed is False
    assert tasks[1].title == "Homework"
    assert tasks[1].completed is True

def test_load_missing_file(tmp_path):
    # Test loading tasks when the JSON file does not exist
    filename = tmp_path / "missing_tasks.json"
    storage = TaskStorage(filename)

    tasks = storage.load_tasks()

    assert tasks == []

def test_save_and_load_tasks(tmp_path):
    # Test that saved tasks retain their information
    filename = tmp_path / "task.json"
    storage = TaskStorage(filename)

    original_tasks = [
        Task(1, "Study", "Review notes"),
        Task(2, "Laundry", "Fold clothes", True)
    ]

    storage.save_tasks(original_tasks)
    loaded_tasks = storage.load_tasks()

    assert len(loaded_tasks) == 2
    assert loaded_tasks[0].task_id == 1
    assert loaded_tasks[0].title == "Study"
    assert loaded_tasks[0].description == "Review notes"
    assert loaded_tasks[0].completed is False

    assert loaded_tasks[1].task_id == 2
    assert loaded_tasks[1].title == "Laundry"
    assert loaded_tasks[1].description == "Fold clothes"
    assert loaded_tasks[1].completed is True

def test_overwrite_existing_file(tmp_path):
    # Test that saving again replaces previous file contents
    filename = tmp_path / "tasks.json"
    storage = TaskStorage(filename)

    storage.save_tasks([Task(1, "Old Task")])
    storage.save_tasks([Task(2, "New Task")])

    tasks = storage.load_tasks()

    assert len(tasks) == 1
    assert tasks[0].title == "New Task"
    assert tasks[0].task_id == 2

def test_load_invalid_json(tmp_path):
    # Test that malformed JSON raises a decoding error
    filename = tmp_path / "tasks.json"

    filename.write_text("{invalid json}", encoding="utf-8")

    storage = TaskStorage(filename)

    with pytest.raises(json.JSONDecodeError):
        storage.load_tasks()

def test_load_empty_json_file(tmp_path):
    # Test that an empty JSON file raises a decoding error
    filename = tmp_path / "tasks.json"

    filename.write_text("", encoding="utf-8")

    storage = TaskStorage(filename)

    with pytest.raises(json.JSONDecodeError):
        storage.load_tasks()

    