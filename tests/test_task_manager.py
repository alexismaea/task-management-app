import pytest

from task_manager import TaskManager

def test_manager_initialization():
    # Test that a new manager starts with no tasks
    manager = TaskManager()

    assert manager.tasks == []
    assert manager.next_id == 1

def test_add_task():
    # Test adding a task successfully
    manager = TaskManager()

    task = manager.add_task("Study", "Review notes")

    assert task.task_id == 1
    assert task.title == "Study"
    assert task.description == "Review notes"
    assert task.completed is False
    assert len(manager.tasks) == 1

def test_add_multiple_tasks():
    # Test that multiple tasks receive unique IDs
    manager = TaskManager()

    task1 = manager.add_task("Study")
    task2 = manager.add_task("Homework")
    task3 = manager.add_task("Laundry")

    assert task1.task_id == 1
    assert task2.task_id == 2
    assert task3.task_id == 3
    assert manager.next_id == 4

def test_add_task_empty_title():
    # Test that an empty task title is rejected
    manager = TaskManager()

    with pytest.raises(ValueError, match="Task title cannot be empty"):
        manager.add_task("")

def test_add_task_whitespace_title():
    # Test that whitespace only titles are rejected
    manager = TaskManager()

    with pytest.raises(ValueError, match="Task title cannot be empty"):
        manager.add_task("   ")

def test_view_tasks():
    # Test retrieving the list of tasks
    manager = TaskManager()

    manager.add_task("Study")
    manager.add_task("Homework")

    tasks = manager.view_tasks()

    assert len(tasks) == 2
    assert tasks[0].title == "Study"
    assert tasks[1].title == "Homework"

def test_view_tasks_returns_copy():
    # Test that changing the returned list does not change the manager
    manager = TaskManager()
    manager.add_task("Study")

    tasks = manager.view_tasks()
    tasks.clear()

    assert len(manager.tasks) == 1

def test_get_existing_task():
    # Test finding a task by its ID
    manager = TaskManager()
    manager.add_task("Study")

    task = manager.get_task(1)

    assert task is not None
    assert task.title == "Study"

def test_get_nonexistent_task():
    # Test searching for an ID that does not exist
    manager = TaskManager()

    assert manager.get_task(99) is None

def test_update_task_title():
    # Test updating a task title
    manager = TaskManager()
    manager.add_task("Old Title")

    updated = manager.update_task(1, title="New Title")

    assert updated.title == "New Title"

def test_update_task_description():
    # Test updating a task description
    manager = TaskManager()
    manager.add_task("Study", "Old Description")

    updated = manager.update_task(1, description="New Description")

    assert updated.description == "New Description"

def test_update_nonexistent_task():
    # Test updating a task that does not exist
    manager = TaskManager()

    with pytest.raises(ValueError, match="Task not found"):
        manager.update_task(99, title="New Title")

def test_update_task_empty_title():
    # Test that updating a title to empty is rejected
    manager = TaskManager()
    manager.add_task("Study")

    with pytest.raises(ValueError, match="Task title cannot be empty"):
        manager.update_task(1, title="")

def test_update_task_whitespace_title():
    # Test that whitespace only title updates are rejected
    manager = TaskManager()
    manager.add_task("Study")

    with pytest.raises(ValueError, match="Task title cannot be empty"):
        manager.update_task(1, title="   ")

def test_complete_task():
    # Test marking a task as completed
    manager = TaskManager()
    manager.add_task("Study")

    completed = manager.complete_task(1)

    assert completed.completed is True

def test_complete_nonexistent_task():
    # Test completing a task that does not exist
    manager = TaskManager()

    with pytest.raises(ValueError, match="Task not found"):
        manager.complete_task(99)

def test_delete_task():
    # Test deleting an existing task
    manager = TaskManager()
    manager.add_task("Study")

    deleted = manager.delete_task(1)

    assert deleted.title == "Study"
    assert manager.view_tasks() == []

def test_delete_nonexistent_task():
    # Test deleing a task that does not exist
    manager = TaskManager()

    with pytest.raises(ValueError, match="Task not found"):
        manager.delete_task(99)

def test_task_ids_not_reused():
    # Test that deleting a task does not reuse its ID
    manager = TaskManager()

    manager.add_task("Study")
    manager.add_task("Homework")

    manager.delete_task(2)

    new_task = manager.add_task("Laundry")

    assert new_task.task_id == 3

def test_task_summary_empty():
    # Test the summary when no tasks exist
    manager = TaskManager()

    summary = manager.get_task_summary()

    assert summary["total"] == 0
    assert summary["completed"] == 0
    assert summary["pending"] == 0

def test_task_summary_all_pending():
    # Test the summary when all tasks are pending
    manager = TaskManager()

    manager.add_task("Study")
    manager.add_task("Homework")
    manager.add_task("Laundry")

    summary = manager.get_task_summary()

    assert summary["total"] == 3
    assert summary["completed"] == 0
    assert summary["pending"] == 3

def test_task_summary_all_completed():
    # Test the summary when all tasks are completed
    manager = TaskManager()

    manager.add_task("Study")
    manager.add_task("Homework")
    manager.add_task("Laundry")

    manager.complete_task(1)
    manager.complete_task(2)
    manager.complete_task(3)

    summary = manager.get_task_summary()

    assert summary["total"] == 3
    assert summary["completed"] == 3
    assert summary["pending"] == 0

def test_task_summary_mixed_statuses():
    # Test the summary with pending and completed tasks
    manager = TaskManager()

    manager.add_task("Study")
    manager.add_task("Homework")
    manager.add_task("Laundry")

    manager.complete_task(2)

    summary = manager.get_task_summary()

    assert summary["total"] == 3
    assert summary["completed"] == 1
    assert summary["pending"] == 2

def test_task_summary_after_deletion():
    # Test that the summary reflects a deleted task
    manager = TaskManager()

    manager.add_task("Study")
    manager.add_task("Homework")
    manager.add_task("Laundry")

    manager.complete_task(2)
    manager.delete_task(2)

    summary = manager.get_task_summary()

    assert summary["total"] == 2
    assert summary["completed"] == 0
    assert summary["pending"] == 2

def test_task_summary_after_completion():
    # Test that the summary reflects a task status change
    manager = TaskManager()

    manager.add_task("Study")
    manager.add_task("Homework")

    summary_before = manager.get_task_summary()

    assert summary_before["total"] == 2
    assert summary_before["completed"] == 0
    assert summary_before["pending"] == 2

    manager.complete_task(1)

    summary_after = manager.get_task_summary()

    assert summary_after["total"] == 2
    assert summary_after["completed"] == 1
    assert summary_after["pending"] == 1


# ==========================================================
# Completion Rate Unit Tests - Version 1.2.0
# ==========================================================

def test_completion_rate_empty():
    # Test the completion rate when no tasks exist
    manager = TaskManager()

    summary = manager.get_task_summary()

    assert summary["completion_rate"] == 0.0


def test_completion_rate_all_pending():
    # Test the completion rate when all tasks are pending
    manager = TaskManager()
    manager.add_task("Study")
    manager.add_task("Homework")
    manager.add_task("Laundry")

    summary = manager.get_task_summary()

    assert summary["completion_rate"] == 0.0


def test_completion_rate_all_completed():
    # Test the completion rate when all tasks are completed
    manager = TaskManager()
    manager.add_task("Study")
    manager.add_task("Homework")
    manager.add_task("Laundry")

    manager.complete_task(1)
    manager.complete_task(2)
    manager.complete_task(3)

    summary = manager.get_task_summary()

    assert summary["completion_rate"] == 100.0


def test_completion_rate_mixed_statuses():
    # Test the completion rate with mixed task statuses
    manager = TaskManager()
    manager.add_task("Study")
    manager.add_task("Homework")
    manager.add_task("Laundry")

    manager.complete_task(2)

    summary = manager.get_task_summary()

    assert summary["completion_rate"] == pytest.approx(100 / 3)


def test_completion_rate_after_completion():
    # Test that the completion rate changes after completing a task
    manager = TaskManager()
    manager.add_task("Study")
    manager.add_task("Homework")

    summary_before = manager.get_task_summary()
    assert summary_before["completion_rate"] == 0.0

    manager.complete_task(1)

    summary_after = manager.get_task_summary()
    assert summary_after["completion_rate"] == 50.0


def test_completion_rate_after_deletion():
    # Test that the completion rate changes after deleting a task
    manager = TaskManager()
    manager.add_task("Study")
    manager.add_task("Homework")
    manager.add_task("Laundry")

    manager.complete_task(1)

    summary_before = manager.get_task_summary()
    assert summary_before["completion_rate"] == pytest.approx(100 / 3)

    manager.delete_task(3)

    summary_after = manager.get_task_summary()
    assert summary_after["completion_rate"] == 50.0

    manager.delete_task(1)

    final_summary = manager.get_task_summary()
    assert final_summary["completion_rate"] == 0.0