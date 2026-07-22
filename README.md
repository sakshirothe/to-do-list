# To-Do List App (Python)

A simple command-line To-Do List application for managing daily tasks. Built with
core Python and the built-in `json` module — no external dependencies.

## Features

- Add a new task
- View all tasks with completion status
- Mark a task as completed
- Delete a task
- Persistent storage via JSON (`tasks.json`)
- Tasks automatically load on startup and save after every change
- Input validation and exception handling (invalid menu choices, out-of-range
  task numbers, corrupted/missing JSON file, keyboard interrupts)

## Requirements

- Python 3.x
- No external libraries required

## Project Structure

```
todo_app/
├── main.py          # Application source code
├── tasks.json        # Persistent task storage (auto-created/updated)
├── README.md          # This file
└── screenshots/        # Screenshots of the app in use
```

## How to Run

```bash
cd todo_app
python main.py
```

## Usage

On launch you'll see a menu:

```
========== TO-DO LIST APP ==========
1. Add a new task
2. View all tasks
3. Mark a task as completed
4. Delete a task
5. Exit
=====================================
```

Enter the number corresponding to the action you want, and follow the prompts.
Tasks persist across runs — close and reopen the app and your list will still
be there.

## Example

```
Choose an option (1-5): 1
Enter task description: Buy groceries
✔ Task added: "Buy groceries"

Choose an option (1-5): 2
--- Your Tasks ---
1. [✗ Pending] Buy groceries

Choose an option (1-5): 3
--- Your Tasks ---
1. [✗ Pending] Buy groceries
Enter task number to complete: 1
✔ Marked as completed: "Buy groceries"
```

## Algorithms

**Add Task:** read task name → store with `completed=False` → save to JSON.

**View Tasks:** load tasks → print each with its status.

**Complete Task:** select task number → set `completed=True` → save file.

**Delete Task:** select task number → remove it from the list → save file.

## Testing Checklist

- [x] Add multiple tasks
- [x] Complete a task
- [x] Delete a task
- [x] Restart application and verify tasks persist
- [x] Handle invalid inputs gracefully (non-numeric input, out-of-range
      numbers, empty task names, corrupted JSON file)

## Future Enhancements

- GUI using Tkinter
- Flask web application
- SQLite database instead of JSON
- User login system
- Due dates and reminders
- Task priorities
- Search and filtering

## Resume Description

> Developed a Python-based To-Do List application implementing CRUD
> operations, JSON-based persistent storage, modular programming, and
> exception handling.
