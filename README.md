
# Task Management Application

## Project Overview

This project is a Python-based command-line Task Management
Application developed for the CS 333 Final Project.

The application allows users to manage tasks, view summary
statistics, and store task information persistently using
a JSON file.

The project demonstrates software testing and DevOps practices,
including automated testing, Test-Driven Development (TDD),
code coverage, continuous integration, automated builds,
and automated deployment.

## Features

- Add new tasks
- View existing tasks
- Update task titles and descriptions
- Mark tasks as completed
- Delete tasks
- View a summary of total, completed, and pending tasks
- Save and load tasks using JSON storage

## Technologies Used

- Python - Application development
- pytest - Unit and integration testing
- pytest-cov - Code coverage measurement
- Git - Version control
- GitHub - Centralized code repository
- GitHub Actions - Automated testing, builds, and deployment
- PyInstaller - Windows executable generation
- GitHub Releases - Application release and distribution
- JSON - Persistent task storage

## Project Structure

```text
task-management-app/
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── release.yml
├── tests/
│   ├── test_task.py
│   ├── test_task_manager.py
│   ├── test_storage.py
│   ├── test_main.py
│   └── test_integration.py
├── .gitignore
├── README.md
├── main.py
├── requirements.txt
├── storage.py
├── task.py
└── task_manager.py
```

### Application Files

- `main.py` - Provides the command-line user interface and
  connects the application components.
- `task.py` - Defines the Task class and individual task operations.
- `task_manager.py` - Manages task creation, retrieval, updates,
  completion, deletion, and summary statistics.
- `storage.py` - Handles saving and loading tasks using JSON storage.
- `requirements.txt` - Lists the required project dependencies.

### Testing Files

- `test_task.py` - Unit tests for the Task class.
- `test_task_manager.py` - Unit tests for the TaskManager class,
  including task operations and summary statistics.
- `test_storage.py` - Unit tests for the TaskStorage class.
- `test_main.py` - Unit tests for the command-line interface,
  including the display of task summary statistics.
- `test_integration.py` - Integration tests that verify how
  application components work together.

### Workflow Files

- `ci.yml` - Automates testing, coverage verification, and
  application builds using GitHub Actions.
- `release.yml` - Automates testing, executable generation,
  and deployment through GitHub Releases.

## Installation

Clone the repository:

```bash
git clone https://github.com/alexismaea/task-management-app.git
cd task-management-app
```

Access to the repository is required because it is private.

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment using Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

Run the application using the following command:

```bash
python main.py
```

The application provides the following menu:

```text
================================
     TASK MANAGEMENT SYSTEM
================================
1. Add Task
2. View Tasks
3. Update Task
4. Complete Task
5. Delete Task
6. Exit
```

Task information is automatically saved to a local `tasks.json`
file when tasks are added, updated, completed, or deleted.

Previously saved tasks are loaded when the application starts.

### Task Summary

The Task Summary feature displays the total number of tasks,
the number of completed tasks, and the number of pending tasks.

The summary is displayed when viewing tasks and when the
task list is displayed before updating, completing, or
deleting a task.

For example, selecting option 2 to view tasks may display
the following output:

```text
--- Your Tasks ---
[1] Study for Final Exam - Pending
    Description: Review lecture notes
[2] Complete CS 333 Project - Completed
    Description: Finish final project demonstration
[3] Laundry - Pending
    Description: Wash clothes

--- Task Summary ---
Total Tasks: 3
Completed Tasks: 1
Pending Tasks: 2
```

When no tasks are available, the application displays:

```text
No tasks available.

--- Task Summary ---
Total Tasks: 0
Completed Tasks: 0
Pending Tasks: 0
```

The summary statistics are calculated dynamically from the
current task list. This ensures that the statistics reflect
task creation, completion, and deletion without requiring
additional information to be stored in the JSON file.

## Running All Tests

Run all unit and integration tests:

```bash
python -m pytest -v
```

## Running Unit Tests

Run the unit tests separately:

```bash
python -m pytest tests/test_task.py tests/test_task_manager.py tests/test_storage.py tests/test_main.py -v
```

The unit tests verify individual application components,
including normal functionality, edge cases, invalid inputs,
error handling, and task summary calculations.

The Task Summary unit tests verify the following scenarios:

1. Calculating summary statistics when no tasks exist.
2. Calculating summary statistics when all tasks are pending.
3. Calculating summary statistics when all tasks are completed.
4. Calculating summary statistics with mixed task statuses.
5. Updating summary statistics after deleting a task.
6. Updating summary statistics after completing a task.
7. Displaying summary statistics when tasks exist.
8. Displaying summary statistics when no tasks exist.

## Running Integration Tests

Run the integration tests separately:

```bash
python -m pytest tests/test_integration.py -v
```

The five integration tests verify the following scenarios:

1. Adding a task and retrieving it from persistent storage.
2. Updating a task and verifying that the changes are saved.
3. Completing a task and verifying that its status is saved.
4. Deleting a task and verifying that it is removed from storage.
5. Performing multiple task operations and verifying the final
   application state after reloading the saved data.

## Measuring Code Coverage

Run the unit tests and enforce the minimum required coverage
of 75%:

```bash
python -m pytest tests/test_task.py tests/test_task_manager.py tests/test_storage.py tests/test_main.py --cov=task --cov=task_manager --cov=storage --cov=main --cov-report=term-missing --cov-report=html --cov-fail-under=75
```

The coverage results are displayed in the terminal. An HTML
coverage report is also generated in the `htmlcov` directory.

The HTML report can be viewed by opening `htmlcov/index.html`
in a web browser.

## Current Testing Results

The following results were obtained after implementing and
locally testing the Task Summary feature for version 1.1.0.

| Test Category | Number of Tests | Result |
|---|---:|---|
| Task unit tests | 12 | Passed |
| TaskManager unit tests | 25 | Passed |
| TaskStorage unit tests | 10 | Passed |
| Main application unit tests | 18 | Passed |
| Total unit tests | 65 | Passed |
| Integration tests | 5 | Passed |
| Total automated tests | 70 | Passed |

All 70 automated tests passed successfully, including the
eight new unit tests introduced for the Task Summary feature.

All 62 original automated tests also continued to pass,
demonstrating that no regressions were detected by the
existing test suite.

### Code Coverage Results

| Application File | Statements | Missed | Statement Coverage |
|---|---:|---:|---:|
| main.py | 73 | 1 | 99% |
| storage.py | 16 | 0 | 100% |
| task.py | 21 | 0 | 100% |
| task_manager.py | 44 | 0 | 100% |
| Total | 154 | 1 | 99.35% |

| Coverage Requirement | Percentage |
|---|---:|
| Required minimum coverage | 75% |
| Achieved unit test coverage | 99.35% |

The application exceeds the minimum required unit test
coverage of 75%.

The only uncovered statement is line 111 in `main.py`,
which is the direct application entry point. The main
function is tested separately through the unit tests.

An additional nine executable statements were introduced
with the Task Summary feature, and all nine statements
are covered by the updated unit test suite.

## Test-Driven Development

Test-Driven Development (TDD) was used to implement the
Task Summary feature for version 1.1.0.

The development process followed the Red-Green-Refactor
cycle.

### Red Phase

Eight new unit tests were written before implementing
the Task Summary feature.

Six tests were added to `test_task_manager.py` to verify
the calculation of summary statistics.

Two tests were added to `test_main.py` to verify the
display of summary statistics in the command-line interface.

The new tests initially failed because the summary
calculation and display functionality had not yet been
implemented.

The initial test results were:

```text
8 failed, 62 passed
```

All original tests continued to pass.

### Green Phase

The `get_task_summary()` method was implemented in
`task_manager.py` to calculate the total, completed,
and pending task counts.

The `display_tasks()` function in `main.py` was updated
to display the summary statistics, including when the
task list is empty.

After implementing the feature, the entire automated
test suite was executed again.

The updated test results were:

```text
70 passed
```

All eight new tests and all 62 original tests passed.

Unit test statement coverage also increased from 99.31%
to 99.35%.

### Refactor Phase

The implementation was reviewed for readability,
maintainability, efficiency, and separation of concerns.

The summary calculation was kept within the TaskManager
class, while the command-line interface remained
responsible for displaying the results.

The implementation calculates the total number of tasks,
counts completed tasks, and determines the number of
pending tasks by subtracting the completed count from
the total count.

This avoids maintaining unnecessary separate counters
or modifying the existing JSON storage structure.

No additional refactoring was necessary after reviewing
the implementation.

### TDD Results

| Development Phase | Passed Tests | Failed Tests |
|---|---:|---:|
| Before adding new tests | 62 | 0 |
| Red phase | 62 | 8 |
| Green phase | 70 | 0 |
| Refactor review | 70 | 0 |

This process demonstrated how automated tests can guide
the implementation of new functionality while protecting
existing application behavior.

## Manual Verification

After completing automated testing, the Task Summary
feature was manually verified through the command-line
interface.

Manual testing was performed in a separate temporary
directory to avoid modifying existing application data.

The following scenarios were successfully verified:

| Testing Scenario | Total Tasks | Completed | Pending | Result |
|---|---:|---:|---:|---|
| View an empty task list | 0 | 0 | 0 | Passed |
| Add three tasks | 3 | 0 | 3 | Passed |
| Complete a task | 3 | 1 | 2 | Passed |
| Update a task | 3 | 1 | 2 | Passed |
| Delete a pending task | 2 | 1 | 1 | Passed |
| Restart the application | 2 | 1 | 1 | Passed |
| Delete a completed task | 1 | 0 | 1 | Passed |

All seven manual verification scenarios passed.

The results confirmed that summary statistics are
updated correctly after task operations and recalculated
from persistent JSON data when the application restarts.

## Continuous Integration

Continuous integration is implemented using GitHub Actions
through the `.github/workflows/ci.yml` workflow.

The workflow automatically runs when changes are pushed to
the repository or when pull requests target the main branch.

The continuous integration workflow performs the following steps:

1. Checks out the repository.
2. Sets up the Python environment.
3. Installs the required dependencies.
4. Runs the unit tests.
5. Enforces the minimum code coverage requirement of 75%.
6. Runs the integration tests.
7. Uploads the HTML coverage report as a workflow artifact.
8. Builds the application using PyInstaller.
9. Uploads the executable as a workflow artifact.

The build job only runs after the automated testing job
completes successfully.

## Automated Builds

PyInstaller is used to package the Python application into
a standalone Windows executable.

The application can also be built locally using the
following command:

```bash
python -m PyInstaller --onefile --name TaskManagementApp main.py
```

The generated executable is located at:

```text
dist/TaskManagementApp.exe
```

GitHub Actions automatically builds and uploads the executable
after all required tests and coverage checks pass.

The standalone executable allows Windows users to run the
application without installing Python or the project dependencies.

## Build Failure Prevention

An intentional failing unit test was created on a separate
branch named `ci-failure-demo` to demonstrate that the
continuous integration workflow prevents application builds
when automated tests fail.

The intentional test incorrectly expected a newly created
task to have a completed status of True.

When the test was pushed to GitHub, the automated testing
job failed and the build job was skipped.

This demonstrated that the continuous integration pipeline
prevents an application build from proceeding when a test fails.

The intentional failing test was kept separate from the
main branch, which continues to contain the passing test suite.

## Automated Deployment

Automated deployment is implemented using GitHub Actions
through the `.github/workflows/release.yml` workflow.

The deployment workflow is triggered when a version tag,
such as `v1.0.0` or `v1.1.0`, is pushed to GitHub.

The deployment workflow automatically:

1. Checks out the tagged version of the repository.
2. Sets up Python and installs the required dependencies.
3. Runs the automated tests and verifies code coverage.
4. Builds the Windows executable using PyInstaller.
5. Creates a versioned GitHub Release.
6. Uploads the executable to the GitHub Release.

For example, the initial application release was created
using the following commands:

```bash
git tag -a v1.0.0 -m "Initial release of Task Management Application"
git push origin v1.0.0
```

The updated application containing the Task Summary
feature was successfully released as version 1.1.0.

After committing the updated feature and verifying that
the continuous integration workflow passed, the new
release was created using the following commands:

```bash
git tag -a v1.1.0 50c018a -m "Add Task Summary feature"
git push origin v1.1.0
```

Pushing the v1.1.0 version tag successfully triggered both
the continuous integration and automated deployment
workflows.

Continuous Integration #9 and Automated Deployment #2
both completed successfully. GitHub Actions automatically
generated and published the updated Windows executable
under the v1.1.0 GitHub Release.

## Downloading the Released Application

The application is available through GitHub Releases:

https://github.com/alexismaea/task-management-app/releases

Access to the private repository is required to download
the released application.

To download and run the application:

1. Navigate to the Releases section of the GitHub repository.
2. Select the latest application release.
3. Download `TaskManagementApp.exe` from the Assets section.
4. Run the downloaded executable.

The initial release, `v1.0.0`, was successfully generated
and published using the automated deployment workflow.

The released executable was downloaded and manually tested
to verify task creation, viewing, updating, completion,
deletion, and persistent JSON storage.

The updated version, `v1.1.0`, was successfully developed,
tested, built, and published using the automated
deployment workflow.

The released Windows executable was downloaded from
GitHub Releases and manually tested using Windows
PowerShell outside of the Python virtual environment.

All seven manual verification scenarios passed, confirming
that the released executable correctly supports task
creation, viewing, updating, completion, deletion,
summary statistics, and persistent JSON storage.

The application was also closed and reopened to verify
that previously saved tasks and their completion statuses
were retained and that summary statistics were correctly
recalculated from the saved data.

These results confirmed that the automatically deployed
application functions as expected without requiring
an active Python development environment.

## Version History

### Version 1.0.0 - Initial Release

- Implemented the core Task Management Application.
- Added task creation, viewing, updating, completion,
  and deletion.
- Implemented persistent JSON storage.
- Created 57 unit tests and five integration tests.
- Successfully passed all 62 automated tests.
- Achieved 99.31% unit test statement coverage.
- Implemented continuous integration using GitHub Actions.
- Implemented automated builds using PyInstaller.
- Demonstrated build failure prevention using an
  intentional failing unit test.
- Implemented automated deployment using GitHub Releases.
- Published and manually verified the Windows executable.

### Version 1.1.0 - Task Summary Feature

- Added summary statistics for total, completed, and
  pending tasks.
- Implemented the Task Summary feature using
  Test-Driven Development.
- Added six TaskManager unit tests.
- Added two command-line interface unit tests.
- Increased the total number of unit tests from 57 to 65.
- Retained all five integration tests.
- Successfully passed all 70 automated tests locally.
- Increased unit test statement coverage to 99.35%.
- Successfully completed all seven manual verification
  scenarios.
- Preserved existing application functionality and
  JSON storage compatibility.
- Successfully passed automated testing and coverage
  verification through GitHub Actions.
- Successfully generated the updated Windows executable
  using the automated build workflow.
- Successfully published version 1.1.0 through the
  automated deployment workflow.
- Downloaded and manually verified the released executable.
- Successfully passed all seven manual verification
  scenarios using the released Windows executable.
- Verified persistent JSON storage after closing and
  reopening the released application.

### Version Comparison

| Metric | Version 1.0.0 | Version 1.1.0 |
|---|---:|---:|
| Menu options | 6 | 6 |
| Task Summary feature | No | Yes |
| Unit tests | 57 | 65 |
| Integration tests | 5 | 5 |
| Total automated tests | 62 | 70 |
| Statement coverage | 99.31% | 99.35% |
| Minimum required coverage | 75% | 75% |
| Automated testing | Yes | Yes |
| Automated builds | Yes | Yes |
| Automated deployment | Yes | Yes |
| Released executable verified | Yes | Yes |
| Release status | Published | Published |

## DevOps Pipeline

The completed DevOps pipeline combines version control,
automated testing, continuous integration, automated builds,
and automated deployment.

The continuous integration process follows this sequence:

```text
Code Change
    |
Git Commit and Push
    |
GitHub Repository
    |
GitHub Actions
    |
Unit Tests and Coverage Verification
    |
Integration Tests
    |
Automated Build using PyInstaller
    |
Executable Artifact
```

The automated deployment process follows this sequence:

```text
Create and Push Version Tag
    |
GitHub Actions Deployment Workflow
    |
Automated Testing and Coverage Verification
    |
Automated Build using PyInstaller
    |
GitHub Release
    |
Downloadable Windows Executable
```

This pipeline improves software quality by automatically
verifying code changes, preventing builds when tests fail,
and simplifying the process of distributing updated
application versions.
