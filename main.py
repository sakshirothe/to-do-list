"""
To-Do List App
--------------
A command-line task manager supporting add, view, complete, delete,
and persistent JSON storage.
"""

import json
import os

TASKS_FILE = "tasks.json"

def load_tasks():
    """Load tasks from the JSON file. Returns an empty list if the file
    doesn't exist or is corrupted."""
    if not os.path.exists(TASKS_FILE):
        return []

    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except (json.JSONDecodeError, OSError) as e:
        print(f"⚠ Could not read {TASKS_FILE} ({e}). Starting with an empty list.")
        return []


def save_tasks(tasks):
    """Save the tasks list to the JSON file."""
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=4)
    except OSError as e:
        print(f"⚠ Error saving tasks: {e}")


def add_task(tasks):
    name = input("Enter task description: ").strip()
    if not name:
        print("⚠ Task cannot be empty.\n")
        return

    tasks.append({"name": name, "completed": False})
    save_tasks(tasks)
    print(f"✔ Task added: \"{name}\"\n")


def view_tasks(tasks):
    if not tasks:
        print("No tasks yet. Add one from the menu!\n")
        return

    print("\n--- Your Tasks ---")
    for i, task in enumerate(tasks, start=1):
        status = "✔ Done" if task["completed"] else "✗ Pending"
        print(f"{i}. [{status}] {task['name']}")
    print()


def _select_task_index(tasks, action_word):
    """Shared helper: show tasks and safely read a valid task number."""
    if not tasks:
        print("No tasks to " + action_word + ".\n")
        return None

    view_tasks(tasks)
    choice = input(f"Enter task number to {action_word}: ").strip()

    if not choice.isdigit():
        print("⚠ Please enter a valid number.\n")
        return None

    index = int(choice) - 1
    if index < 0 or index >= len(tasks):
        print("⚠ Task number out of range.\n")
        return None

    return index


def complete_task(tasks):
    index = _select_task_index(tasks, "complete")
    if index is None:
        return

    if tasks[index]["completed"]:
        print(f"ℹ \"{tasks[index]['name']}\" is already completed.\n")
        return

    tasks[index]["completed"] = True
    save_tasks(tasks)
    print(f"✔ Marked as completed: \"{tasks[index]['name']}\"\n")


def delete_task(tasks):
    index = _select_task_index(tasks, "delete")
    if index is None:
        return

    removed = tasks.pop(index)
    save_tasks(tasks)
    print(f"🗑 Deleted task: \"{removed['name']}\"\n")

MENU = """
========== TO-DO LIST APP ==========
1. Add a new task
2. View all tasks
3. Mark a task as completed
4. Delete a task
5. Exit
=====================================
"""


def main():
    tasks = load_tasks()
    print("Welcome to your To-Do List!")

    while True:
        print(MENU)
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("Goodbye! Your tasks have been saved. 👋")
            break
        else:
            print("⚠ Invalid choice. Please enter a number between 1 and 5.\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrupted. Exiting safely without losing changes already saved.")
