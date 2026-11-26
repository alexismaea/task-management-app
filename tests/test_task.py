import pytest

from task import Task

def test_create_task():
    # Test that a task is initialized correctly
    task = Task(1, "Study", "Review lecture notes")

    assert task.task_id == 1
    assert task.title == "Study"
    assert task.description == "Review lecture notes"
    assert task.completed is False

def test_create_task_with_defaults():
    # Test default description and completion status
    task = Task(2, "Complete homework")

    assert task.description == ""
    assert task.completed is False

def test_mark_completed():
    # Test that a task can be marked as completed
    task = Task(1, "Study")

    task.mark_completed()

    assert task.completed is True

def test_update_title():
    # Test updating a task's title
    task = Task(1, "Old Title")

    task.update(title="New Title")

    assert task.title == "New Title"

def test_update_description():
    # Test updating a task's description
    task = Task(1, "Study", "Old Descripton")

    task.update(description="New Description")

    assert task.description == "New Description"

def test_update_both_fields():
    # Test updating both title and description
    task = Task(1, "Old Title", "Old Description")

    task.update(
        title="New Title",
        description="New Description"
    )

    assert task.title == "New Title"
    assert task.description == "New Description"

def test_update_without_changes():
    # Test that omitted fields remain unchanged 
    task = Task(1, "Study", "Review notes")

    task.update()

    assert task.title == "Study"
    assert task.description == "Review notes"

def test_to_dict():
    # Test converting a Task object to a dictionary
    task = Task(1, "Study", "Review notes")

    result = task.to_dict()

    assert result == {
        "task_id": 1,
        "title": "Study",
        "description": "Review notes",
        "completed": False
    }

def test_from_dict():
    # Test creating a Task object from dictionary data
    data = {
        "task_id": 1,
        "title": "Study",
        "description": "Review notes",
        "completed": True
    }

    task = Task.from_dict(data)

    assert task.task_id == 1
    assert task.title == "Study"
    assert task.description == "Review notes"
    assert task.completed is True

def test_from_dict_defaults():
    # Test loading task data with optional fields missing
    data = {
        "task_id": 1,
        "title": "Study"
    }

    task = Task.from_dict(data)

    assert task.description == ""
    assert task.completed is False

def test_task_string_pending():
    # Test string representation of a pending task
    task = Task(1, "Study")

    assert str(task) == "[1] Study - Pending"

def test_task_string_completed():
    # Test string representation of a completed task
    task = Task(1, "Study", completed=True)

    assert str(task) == "[1] Study - Completed"


def test_intentional_ci_failure():
    # Intentionally fail to demonstrate CI build prevention
    task = Task(1, "CI Failure Demo")

    assert task.completed is True