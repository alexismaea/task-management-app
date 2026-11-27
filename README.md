# Task Management Application

## Project Overview

This project is a Python-based command-line Task Management
Application developed for the CS 333 Final Project.

The application allows users to manage tasks and stores task
information persistently using a JSON file.

The project demonstrates software testing and DevOps practices,
including automated testing, code coverage, continuous
integration, automated builds, and automated deployment.

## Features

- Add new tasks
- View existing tasks
- Update task titles and descriptions
- Mark tasks as completed
- Delete tasks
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
  completion, and deletion.
- `storage.py` - Handles saving and loading tasks using JSON storage.
- `requirements.txt` - Lists the required project dependencies.

### Testing Files

- `test_task.py` - Unit tests for the Task class.
- `test_task_manager.py` - Unit tests for the TaskManager class.
- `test_storage.py` - Unit tests for the TaskStorage class.
- `test_main.py` - Unit tests for the command-line interface.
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
and error handling.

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

| Test Category | Number of Tests | Result |
|---|---:|---|
| Task unit tests | 12 | Passed |
| TaskManager unit tests | 19 | Passed |
| TaskStorage unit tests | 10 | Passed |
| Main application unit tests | 16 | Passed |
| Total unit tests | 57 | Passed |
| Integration tests | 5 | Passed |
| Total automated tests | 62 | Passed |

### Code Coverage Results

| Application File | Statement Coverage |
|---|---:|
| main.py | 99% |
| storage.py | 100% |
| task.py | 100% |
| task_manager.py | 100% |
| Total coverage | 99.31% |
| Required minimum coverage | 75% |

The application exceeds the minimum required unit test
coverage of 75%.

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
such as `v1.0.0`, is pushed to GitHub.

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

Pushing the version tag automatically triggers the deployment
workflow without requiring a manual application build or
manual executable upload.

## Downloading the Released Application

The application is available through GitHub Releases:

https://github.com/alexismaea/task-management-app/releases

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