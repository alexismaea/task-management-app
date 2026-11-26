# Task Management Application

## Project Overview
This project is a Python-based command-line Task Management
Application developed for the CS 333 Final Project.

The application allows users to manage tasks and stores task
information persistently using a JSON file.

The project demonstrates software testing and DevOps practices,
including automated testing, code coverage, continuous
integration, automated builds, and deployment.

## Features
- Add new tasks
- View existing tasks
- Update task titles and descriptions
- Mark tasks as completed
- Delete tasks
- Save and load tasks using JSON storage

## Technologies Used
- Python
- pytest
- pytest-cov
- Git
- GitHub
- GitHub Actions (planned)
- PyInstaller
- GitHub Releases (planned)

## Installation
Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application
```bash
python main.py
```

## Running All Tests
```bash
python -m pytest -v
```

## Running Integration Tests
```bash
python -m pytest tests/test_integration.py -v
```

## Measuring Code Coverage
```bash
python -m pytest tests/test_task.py tests/test_task_manager.py tests/test_storage.py tests/test_main.py --cov=task --cov=task_manager --cov=storage --cov=main --cov-report=term-missing --cov-fail-under=75
```

## Current Testing Results
- Original test suite: 57 passing tests
- Dedicated integration tests: 5 passing tests
- Total automated tests: 62 passing tests
- Statement coverage: 99.31%
- Required minimum coverage: 75%

## DevOps Pipeline
The planned DevOps pipeline will use GitHub Actions to
automatically execute tests, enforce the minimum coverage
requirement, build the application using PyInstaller, and
publish executable releases through GitHub Releases.