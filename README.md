# Task Tracker CLI

A simple command-line task tracker built with Python. It allows users to manage their tasks directly from the terminal.

## Features

- Add new tasks
- List all tasks
- Update existing tasks
- Delete tasks
- Track task completion
- Store tasks locally using JSON

## Requirements

- Python 3.x

## Installation

Clone the repository:

```bash
git clone https://github.com/USERNAME/task-tracker-cli.git
```

Navigate into the project directory:

```bash
cd task-tracker-cli
```

## Usage

Add a task:

```bash
python3 main.py add "Finish homework"
```

List all tasks:

```bash
python3 main.py list
```

Update a task:

```bash
python3 main.py update 1 "Complete Python project"
```

Delete a task:

```bash
python3 main.py delete 1
```

Mark a task as complete:

```bash
python3 main.py mark-done 1
```

## Technologies

- Python
- argparse
- JSON
