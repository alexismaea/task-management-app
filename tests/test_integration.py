from task_manager import TaskManager
from storage import TaskStorage

def reload_manager(filename):
    # Create a new manager using previously saved tasks
    storage = TaskStorage(filename)
    manager = TaskManager()

    manager.tasks = storage.load_tasks()

    if manager.tasks:
        manager.next_id = max(
            task.task_id for task in manager.tasks
        ) + 1

    return manager

def test_add_and_retrieve_task(tmp_path):
    # Integration Test 1: Add, save, and retrieve a task
    filename = tmp_path / "tasks.json"

    manager = TaskManager()
    storage = TaskStorage(filename)

    # Add a task using TaskManager.
    task = manager.add_task("Study", "Review lecture notes")

    # Save tasks using TaskStorage.
    storage.save_tasks(manager.view_tasks())

    # Reload tasks into a new manager.
    reloaded_manager = reload_manager(filename)
    retrieved_task = reloaded_manager.get_task(task.task_id)

    # Verify that the task was saved and retrieved correctly.
    assert retrieved_task is not None
    assert retrieved_task.task_id == 1
    assert retrieved_task.title == "Study"
    assert retrieved_task.description == "Review lecture notes"
    assert retrieved_task.completed is False

def test_update_task_and_persist(tmp_path):
    # Integration Test 2: Update a task and persist changes
    filename = tmp_path / "tasks.json"

    manager = TaskManager()
    storage = TaskStorage(filename)

    # Create and save the original task.
    task = manager.add_task("Old Title", "Old Description")
    storage.save_tasks(manager.view_tasks())

    # Reload and update the task.
    manager = reload_manager(filename)

    manager.update_task(
        task.task_id,
        title="New Title",
        description="New Description"
    )

    # Save the updated task.
    storage.save_tasks(manager.view_tasks())

    # Reload and verify the changes.
    reloaded_manager = reload_manager(filename)
    updated_task = reloaded_manager.get_task(task.task_id)

    assert updated_task is not None
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"
    assert updated_task.completed is False


def test_complete_task_and_persist(tmp_path):
    # Integration Test 3: Complete a task and persist its status
    filename = tmp_path / "tasks.json"

    manager = TaskManager()
    storage = TaskStorage(filename)

    # Create and save a pending task.
    task = manager.add_task("Homework", "Finish assignment")
    storage.save_tasks(manager.view_tasks())

    # Reload and complete the task.
    manager = reload_manager(filename)
    manager.complete_task(task.task_id)

    # Save the updated completion status.
    storage.save_tasks(manager.view_tasks())

    # Reload and verify the completion status.
    reloaded_manager = reload_manager(filename)
    completed_task = reloaded_manager.get_task(task.task_id)

    assert completed_task is not None
    assert completed_task.completed is True
    assert completed_task.title == "Homework"


def test_delete_task_and_persist(tmp_path):
    # Integration Test 4: Delete a task and persist its removal
    filename = tmp_path / "tasks.json"

    manager = TaskManager()
    storage = TaskStorage(filename)

    # Create two tasks and save them.
    task1 = manager.add_task("Study")
    task2 = manager.add_task("Laundry")

    storage.save_tasks(manager.view_tasks())

    # Reload and delete the first task.
    manager = reload_manager(filename)
    manager.delete_task(task1.task_id)

    # Save the remaining tasks.
    storage.save_tasks(manager.view_tasks())

    # Reload and verify that the deleted task is gone.
    reloaded_manager = reload_manager(filename)

    assert reloaded_manager.get_task(task1.task_id) is None
    assert len(reloaded_manager.view_tasks()) == 1

    remaining_task = reloaded_manager.get_task(task2.task_id)

    assert remaining_task is not None
    assert remaining_task.title == "Laundry"


def test_multiple_task_operations(tmp_path):
    # Integration Test 5: Perform multiple operations and reload
    filename = tmp_path / "tasks.json"

    manager = TaskManager()
    storage = TaskStorage(filename)

    # Create three tasks.
    task1 = manager.add_task("Study", "Review notes")
    task2 = manager.add_task("Homework", "Finish assignment")
    task3 = manager.add_task("Laundry", "Fold clothes")

    storage.save_tasks(manager.view_tasks())

    # Reload the saved tasks.
    manager = reload_manager(filename)

    # Update the first task.
    manager.update_task(
        task1.task_id,
        title="Study for Final Exam",
        description="Review all lecture notes"
    )
    storage.save_tasks(manager.view_tasks())

    # Complete the second task.
    manager.complete_task(task2.task_id)
    storage.save_tasks(manager.view_tasks())

    # Delete the third task.
    manager.delete_task(task3.task_id)
    storage.save_tasks(manager.view_tasks())

    # Reload the final saved state.
    reloaded_manager = reload_manager(filename)

    updated_task = reloaded_manager.get_task(task1.task_id)
    completed_task = reloaded_manager.get_task(task2.task_id)
    deleted_task = reloaded_manager.get_task(task3.task_id)

    # Verify that exactly two tasks remain.
    assert len(reloaded_manager.view_tasks()) == 2

    # Verify the updated task.
    assert updated_task is not None
    assert updated_task.title == "Study for Final Exam"
    assert updated_task.description == "Review all lecture notes"
    assert updated_task.completed is False

    # Verify the completed task.
    assert completed_task is not None
    assert completed_task.completed is True

    # Verify that the deleted task no longer exists.
    assert deleted_task is None
