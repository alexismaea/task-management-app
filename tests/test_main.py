import pytest

from main import display_menu, display_tasks, main
from task_manager import TaskManager
from storage import TaskStorage

def simulate_inputs(monkeypatch, responses):
    # Provide simulated keyboard input to the CLI
    answers = iter(responses)
    monkeypatch.setattr(
        "builtins.input",
        lambda prompt="": next(answers)
    )

def test_display_menu(capsys):
    # Test that all menu options are displayed
    display_menu()
    output = capsys.readouterr().out

    assert "TASK MANAGEMENT SYSTEM" in output
    assert "1. Add Task" in output
    assert "2. View Tasks" in output
    assert "3. Update Task" in output
    assert "4. Complete Task" in output
    assert "5. Delete Task" in output
    assert "6. Exit" in output

def test_display_tasks_empty(capsys):
    # Test displaying an empty task list
    manager = TaskManager()

    display_tasks(manager)
    output = capsys.readouterr().out

    assert "No tasks available." in output

def test_display_tasks_with_tasks(capsys):
    # Test displaying tasks and descriptions
    manager = TaskManager()
    manager.add_task("Study", "Review notes")

    display_tasks(manager)
    output = capsys.readouterr().out

    assert "Study" in output
    assert "Review notes" in output
    assert "Pending" in output

def test_main_exit(monkeypatch, tmp_path, capsys):
    # Test exiting the application
    monkeypatch.chdir(tmp_path)
    simulate_inputs(monkeypatch, ["6"])

    main()
    output = capsys.readouterr().out

    assert "Thank you for using" in output

def test_main_add_task(monkeypatch, tmp_path, capsys):
    # Test adding a task through the CLI
    monkeypatch.chdir(tmp_path)
    simulate_inputs(
        monkeypatch,
        ["1", "Study", "Review notes", "6"]
    )

    main()

    output = capsys.readouterr().out
    tasks = TaskStorage().load_tasks()

    assert "Task added successfully" in output
    assert len(tasks) == 1
    assert tasks[0].title == "Study"

def test_main_view_tasks(monkeypatch, tmp_path, capsys):
    # Test viewing previously saved tasks
    monkeypatch.chdir(tmp_path)

    manager = TaskManager()
    manager.add_task("Homework", "Finish assignment")
    TaskStorage().save_tasks(manager.view_tasks()) 

    simulate_inputs(monkeypatch, ["2", "6"])
    main()

    output = capsys.readouterr().out

    assert "Homework" in output
    assert "Finish assignment" in output

def test_main_update_task(monkeypatch, tmp_path, capsys):
    # Test updating a task through the CLI
    monkeypatch.chdir(tmp_path)

    manager = TaskManager()
    manager.add_task("Old Title", "Old Description")
    TaskStorage().save_tasks(manager.view_tasks())

    simulate_inputs(
        monkeypatch, ["3", "1", "New Title", "New Description", "6"]
    )

    main()

    tasks = TaskStorage().load_tasks()
    output = capsys.readouterr().out

    assert "Task updated successfully" in output
    assert tasks[0].title == "New Title"
    assert tasks[0].description == "New Description"

def test_main_complete_task(monkeypatch, tmp_path, capsys):
    # Test completing a task through the CLI
    monkeypatch.chdir(tmp_path)

    manager = TaskManager()
    manager.add_task("Study")
    TaskStorage().save_tasks(manager.view_tasks())

    simulate_inputs(monkeypatch, ["4", "1", "6"])
    main()

    tasks = TaskStorage().load_tasks()
    output = capsys.readouterr().out

    assert "Task completed successfully" in output
    assert tasks[0].completed is True

def test_main_delete_task(monkeypatch, tmp_path, capsys):
    # Test deleting a task through the CLI
    monkeypatch.chdir(tmp_path)

    manager = TaskManager()
    manager.add_task("Study")
    TaskStorage().save_tasks(manager.view_tasks())

    simulate_inputs(monkeypatch, ["5", "1", "6"])
    main()

    tasks = TaskStorage().load_tasks()
    output = capsys. readouterr().out

    assert "Task deleted successfully" in output
    assert tasks == []

def test_main_invalid_menu_choice(monkeypatch, tmp_path, capsys):
    # Test handling an invalid menu option
    monkeypatch.chdir(tmp_path)
    simulate_inputs(monkeypatch,["9", "6"])

    main()
    output = capsys.readouterr().out

    assert "Invalid choice" in output

def test_main_invalid_task_id(monkeypatch, tmp_path, capsys):
    # Test handling a nonnumeric task ID
    monkeypatch.chdir(tmp_path)
    simulate_inputs(monkeypatch, ["4", "abc", "6"])

    main()
    output = capsys.readouterr().out

    assert "Error:" in output

def test_main_nonexistent_task(monkeypatch, tmp_path, capsys):
    # Test handling a task ID that does not exist
    monkeypatch.chdir(tmp_path)
    simulate_inputs(monkeypatch, ["5", "99", "6"])

    main()
    output = capsys.readouterr().out

    assert "Task not found" in output

def test_main_empty_title(monkeypatch, tmp_path, capsys):
    # Test rejecting a task with an empty title
    monkeypatch.chdir(tmp_path)
    simulate_inputs(monkeypatch, ["1", "", "Description", "6"])

    main()
    output = capsys.readouterr().out

    assert "Task title cannot be empty" in output
    assert TaskStorage().load_tasks() == []

def test_main_keep_existing_fields(monkeypatch, tmp_path):
    # Test keeping existing fields when updates are blank
    monkeypatch.chdir(tmp_path)

    manager = TaskManager()
    manager.add_task("Study", "Review notes")
    TaskStorage().save_tasks(manager.view_tasks())

    simulate_inputs(monkeypatch, ["3", "1", "", "", "6"])
    main()

    tasks = TaskStorage().load_tasks()

    assert tasks[0].title == "Study"
    assert tasks[0].description == "Review notes"

def test_main_next_id_after_loading(monkeypatch, tmp_path):
    # Test assigning the next ID after loading saved tasks
    monkeypatch.chdir(tmp_path)

    manager = TaskManager()
    manager.add_task("First")
    manager.add_task("Second")
    TaskStorage().save_tasks(manager.view_tasks())

    simulate_inputs(monkeypatch, ["1", "Third", "", "6"])
    main()

    tasks = TaskStorage().load_tasks()

    assert len(tasks) == 3
    assert tasks[2].task_id == 3

def test_main_file_save_error(monkeypatch, tmp_path, capsys):
    # Test handling an operating system error while saving
    monkeypatch.chdir(tmp_path)

    def fail_save(self, tasks):
        raise OSError("Simulated disk error")

    monkeypatch.setattr(TaskStorage, "save_tasks", fail_save)
    simulate_inputs(monkeypatch, ["1", "Study", "", "6"])

    main()
    output = capsys.readouterr().out

    assert "File error:" in output
    assert "Simulated disk error" in output

def test_display_tasks_summary(capsys):
    # Test displaying the summary with existing tasks
    manager = TaskManager()

    manager.add_task("Study", "Review notes")
    manager.add_task("Homework", "Finish assignment")
    manager.add_task("Laundry", "Wash clothes")

    manager.complete_task(2)

    display_tasks(manager)
    output = capsys.readouterr().out

    assert "--- Task Summary ---" in output
    assert "Total Tasks: 3" in output
    assert "Completed Tasks: 1" in output
    assert "Pending Tasks: 2" in output

def test_display_tasks_empty_summary(capsys):
    # Test displaying the summary when no tasks exist
    manager = TaskManager()

    display_tasks(manager)
    output = capsys.readouterr().out

    assert "No tasks available." in output
    assert "--- Task Summary ---" in output
    assert "Total Tasks: 0" in output
    assert "Completed Tasks: 0" in output
    assert "Pending Tasks: 0" in output


# ==========================================================
# Completion Rate Display Tests - Version 1.2.0
# ==========================================================

def test_display_completion_rate(capsys):
    # Test displaying the completion rate with existing tasks
    manager = TaskManager()
    manager.add_task("Study", "Review notes")
    manager.add_task("Homework", "Finish assignment")
    manager.add_task("Laundry", "Wash clothes")

    manager.complete_task(2)

    display_tasks(manager)

    output = capsys.readouterr().out

    assert "Completion Rate: 33.33%" in output


def test_display_empty_completion_rate(capsys):
    # Test displaying the completion rate when no tasks exist
    manager = TaskManager()

    display_tasks(manager)

    output = capsys.readouterr().out

    assert "No tasks available." in output
    assert "Completion Rate: 0.00%" in output
