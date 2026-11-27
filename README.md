# Task CLI

A lightweight command-line task manager built with Python. Manage your tasks directly from your terminal without needing a graphical interface.

## Features

- Add new tasks
- List all tasks
- Update existing tasks
- Delete tasks
- Mark tasks as complete
- Store tasks locally using JSON

## Requirements

- Python 3.10 or later
- pip

## Installation

Clone the repository:

```bash
git clone https://github.com/USERNAME/task-cli.git
```

Navigate into the project directory:

```bash
cd task-cli
```

Install the project:

```bash
pip install -e .
```

## Usage

Once installed, you can use `task-cli` directly from your terminal.

Add a task:

```bash
task-cli add "Finish homework"
```

List all tasks:

```bash
task-cli list
```

Update a task:

```bash
task-cli update 1 "Complete Python project"
```

Delete a task:

```bash
task-cli delete 1
```

Mark a task as complete:

```bash
task-cli mark-done 1
```

## Technologies

- **Python** – Main programming language
- **argparse** – Command-line argument parsing
- **JSON** – Local task storage
- **setuptools** – Package building and installation

## Project Structure

```text
task-cli/
├── main.py
├── tasks.json
├── pyproject.toml
└── README.md
```
## Project idea
 https://roadmap.sh/projects/task-tracker
 
## Author

Justin Otto

## License

This project is licensed under the MIT License.