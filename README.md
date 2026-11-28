# Task Management Application

## Project Overview

This project is a Python-based command-line Task Management
Application developed for the CS 333 Final Project.

The application allows users to manage tasks, view summary
statistics and completion rates, and store task information
persistently using JSON storage.

The project demonstrates software testing and DevOps practices,
including Test-Driven Development (TDD), automated testing,
code coverage, continuous integration, automated builds,
and automated deployment.

Current Version: v1.2.0

## Features

- Add new tasks
- View existing tasks
- Update task titles and descriptions
- Mark tasks as completed
- Delete tasks
- View total, completed, and pending task counts
- View the percentage of completed tasks
- Save and load tasks using persistent JSON storage

## Technologies Used

- Python - Application development
- pytest - Unit and integration testing
- pytest-cov - Code coverage measurement
- Git - Version control
- GitHub - Centralized code repository
- GitHub Actions - Automated testing, builds, and deployment
- PyInstaller - Windows executable generation
- GitHub Releases - Application distribution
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

- `main.py` - Provides the command-line user interface.
- `task.py` - Defines the Task class and individual task operations.
- `task_manager.py` - Manages tasks, summary statistics, and
  completion rate calculations.
- `storage.py` - Handles persistent JSON storage.
- `requirements.txt` - Lists the required project dependencies.

### Testing Files

- `test_task.py` - Unit tests for the Task class.
- `test_task_manager.py` - Unit tests for the TaskManager class.
- `test_storage.py` - Unit tests for the TaskStorage class.
- `test_main.py` - Unit tests for the command-line interface.
- `test_integration.py` - Integration tests for application components.

### Workflow Files

- `ci.yml` - Automates testing, coverage verification, and builds.
- `release.yml` - Automates testing, builds, and deployment.

## Installation

Clone the repository:

```bash
git clone https://github.com/alexismaea/task-management-app.git
cd task-management-app
```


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

Run the application:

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
file and loaded when the application starts.

### Task Summary and Completion Rate

The application displays summary statistics and the percentage
of completed tasks when viewing the task list.

Example output:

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
Completion Rate: 33.33%
```

The completion rate is calculated using the following formula:

```text
Completion Rate = (Completed Tasks / Total Tasks) * 100
```

When no tasks exist, the completion rate is 0.00%.

Summary statistics and completion rates are calculated dynamically
from the current task list without modifying the existing JSON
storage structure.

## Automated Testing

The application uses pytest for unit and integration testing.

### Running All Tests

```bash
python -m pytest -v
```

### Running Unit Tests

```bash
python -m pytest tests/test_task.py tests/test_task_manager.py tests/test_storage.py tests/test_main.py -v
```

The unit tests verify individual application components,
including normal functionality, edge cases, invalid inputs,
error handling, summary statistics, and completion rate
calculations.

### Running Integration Tests

```bash
python -m pytest tests/test_integration.py -v
```

The five integration tests verify the following scenarios:

1. Adding a task and retrieving it from persistent storage.
2. Updating a task and verifying that the changes are saved.
3. Completing a task and verifying that its status is saved.
4. Deleting a task and verifying that it is removed from storage.
5. Performing multiple task operations and verifying the final
   application state after reloading saved data.

### Testing Results

The following results were obtained after implementing
version 1.2.0:

| Test Category | Number of Tests | Result |
|---|---:|---|
| Task unit tests | 12 | Passed |
| TaskManager unit tests | 31 | Passed |
| TaskStorage unit tests | 10 | Passed |
| Main application unit tests | 20 | Passed |
| Total unit tests | 73 | Passed |
| Integration tests | 5 | Passed |
| Total automated tests | 78 | Passed |

All 78 automated tests passed successfully.

## Code Coverage

Unit test coverage is measured using pytest-cov.

Run the unit tests and enforce the minimum required
coverage of 75%:

```bash
python -m pytest tests/test_task.py tests/test_task_manager.py tests/test_storage.py tests/test_main.py --cov=task --cov=task_manager --cov=storage --cov=main --cov-report=term-missing --cov-report=html --cov-fail-under=75
```

An HTML coverage report is generated in the `htmlcov` directory
and can be viewed by opening `htmlcov/index.html` in a browser.

### Coverage Results

| Application File | Statements | Missed | Statement Coverage |
|---|---:|---:|---:|
| main.py | 74 | 1 | 99% |
| storage.py | 16 | 0 | 100% |
| task.py | 21 | 0 | 100% |
| task_manager.py | 45 | 0 | 100% |
| Total | 156 | 1 | 99.36% |

- Required minimum unit test coverage: 75%
- Achieved unit test coverage: 99.36%

The application exceeds the minimum required unit test
coverage by 24.36 percentage points.

## Test-Driven Development

Test-Driven Development (TDD) was used to introduce the
Task Summary and Completion Rate features.

The development process followed the Red-Green-Refactor cycle:

1. Red - Introduce tests for the expected feature behavior
   before enabling its implementation.
2. Green - Implement the functionality required to pass
   the new tests.
3. Refactor - Review the implementation for readability,
   maintainability, and separation of concerns.

Eight unit tests were introduced for each feature, including
six TaskManager tests and two command-line interface tests.

| Development Stage | Passing Tests | Unit Test Coverage |
|---|---:|---:|
| Initial application (v1.0.0) | 62 | 99.31% |
| Task Summary (v1.1.0) | 70 | 99.35% |
| Completion Rate (v1.2.0) | 78 | 99.36% |

All previously existing tests continued to pass after each
feature was implemented.

## Continuous Integration

Continuous integration is implemented using GitHub Actions
through `.github/workflows/ci.yml`.

The workflow automatically runs when changes are pushed to
the repository or when pull requests target the main branch.

The workflow performs the following steps:

1. Checks out the repository.
2. Sets up Python and installs the required dependencies.
3. Runs the unit tests.
4. Enforces the minimum code coverage requirement of 75%.
5. Runs the integration tests.
6. Uploads the HTML coverage report.
7. Builds the Windows executable using PyInstaller.
8. Uploads the executable as a workflow artifact.

The build job only runs after the automated testing job
completes successfully.

The workflow produces two artifacts:

- `TaskManagementApp-Windows` - Generated Windows executable.
- `coverage-report` - HTML unit test coverage report.

## Automated Builds

PyInstaller packages the Python application into a standalone
Windows executable.

The application can also be built locally:

```bash
python -m PyInstaller --onefile --name TaskManagementApp main.py
```

The generated executable is located at:

```text
dist/TaskManagementApp.exe
```

The executable allows Windows users to run the application
without installing Python or the project dependencies.

## Build Failure Prevention

An intentional failing unit test was created on a separate
branch named `ci-failure-demo`.

The test incorrectly expected a newly created task to have
a completed status of True.

When the test was pushed to GitHub, the automated testing
job failed and the build job was skipped.

This demonstrated that the continuous integration workflow
prevents application builds when automated tests fail.

The intentional failing test remains separate from the
main branch.

## Automated Deployment

Automated deployment is implemented using GitHub Actions
through `.github/workflows/release.yml`.

The deployment workflow is triggered when a version tag
is pushed to GitHub.

The workflow automatically:

1. Checks out the tagged version of the repository.
2. Sets up Python and installs the required dependencies.
3. Runs automated tests and verifies code coverage.
4. Builds the Windows executable using PyInstaller.
5. Creates a versioned GitHub Release.
6. Uploads the executable to the release.

For example, version 1.2.0 was deployed using the following
commands:

```bash
git tag -a v1.2.0 -m "Add Completion Rate feature"
git push origin v1.2.0
```

Pushing the version tag initiates the automated deployment
process without requiring manual executable generation,
release creation, or artifact uploads.

### Latest Workflow Results

| Workflow | Branch or Tag | Result |
|---|---|---|
| Continuous Integration #11 | main | Success |
| Continuous Integration #12 | v1.2.0 | Success |
| Automated Deployment #3 | v1.2.0 | Success |

All three workflows successfully processed commit `4a88396`,
which contains the Completion Rate feature and its automated
tests.

## Downloading the Released Application

The application is available through GitHub Releases:

https://github.com/alexismaea/task-management-app/releases

Access to the private repository is required.

To download and run the application:

1. Navigate to the Releases section of the repository.
2. Select the latest application release.
3. Download `TaskManagementApp.exe` from the Assets section.
4. Place the executable in a writable directory.
5. Run the downloaded executable.

The application stores task information in a local `tasks.json`
file in its working directory.

## Manual Verification

The released v1.2.0 Windows executable was manually tested
during the narrated Final Project Demonstration.

| Testing Scenario | Total Tasks | Completed | Pending | Completion Rate | Result |
|---|---:|---:|---:|---:|---|
| View an empty task list | 0 | 0 | 0 | 0.00% | Passed |
| Add three tasks | 3 | 0 | 3 | 0.00% | Passed |
| Complete a task | 3 | 1 | 2 | 33.33% | Passed |
| Update a task | 3 | 1 | 2 | 33.33% | Passed |
| Delete a pending task | 2 | 1 | 1 | 50.00% | Passed |
| Restart the application | 2 | 1 | 1 | 50.00% | Passed |
| Complete the remaining task | 2 | 2 | 0 | 100.00% | Passed |

All seven manual verification scenarios passed.

The results confirmed that the Completion Rate feature,
existing task management functionality, and persistent
JSON storage function correctly in the released application.

## Version History

### Version 1.0.0 - Initial Release

- Implemented core task management functionality.
- Implemented persistent JSON storage.
- Created 57 unit tests and five integration tests.
- Achieved 99.31% unit test coverage.
- Implemented automated testing, builds, and deployment.
- Published and manually verified the Windows executable.

### Version 1.1.0 - Task Summary Feature

- Added total, completed, and pending task counts.
- Added eight unit tests using Test-Driven Development.
- Increased unit test coverage to 99.35%.
- Passed all 70 automated tests.
- Automatically deployed and manually verified the
  updated executable.

### Version 1.2.0 - Completion Rate Feature

- Added the percentage of completed tasks.
- Formatted completion rates using two decimal places.
- Handled empty task lists to prevent division by zero.
- Added eight additional unit tests.
- Increased unit test coverage to 99.36%.
- Passed all 78 automated tests.
- Successfully completed automated testing, builds,
  and deployment.
- Passed all seven manual verification scenarios.
- Demonstrated the complete DevOps lifecycle during
  the narrated Final Project Demonstration.

### Version Comparison

| Metric | v1.0.0 | v1.1.0 | v1.2.0 |
|---|---:|---:|---:|
| Task Summary | No | Yes | Yes |
| Completion Rate | No | No | Yes |
| Unit tests | 57 | 65 | 73 |
| Integration tests | 5 | 5 | 5 |
| Total passing tests | 62 | 70 | 78 |
| Unit test coverage | 99.31% | 99.35% | 99.36% |
| Automated testing | Yes | Yes | Yes |
| Automated builds | Yes | Yes | Yes |
| Automated deployment | Yes | Yes | Yes |
| Released executable verified | Yes | Yes | Yes |

## DevOps Pipeline

### Continuous Integration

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

If automated testing or coverage verification fails,
the build job is skipped.

### Automated Deployment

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

The completed pipeline improves software quality by automatically
verifying code changes, preventing builds when tests fail, and
simplifying the distribution of updated application versions.