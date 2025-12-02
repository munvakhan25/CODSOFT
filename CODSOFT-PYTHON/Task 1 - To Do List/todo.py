import json
import os
from pathlib import Path
DATA_FILE = Path(os.environ.get("TODO_DATA_FILE", Path(__file__).parent / "tasks.json"))
def load_tasks():
    """Load tasks from file if it exists."""
    if not DATA_FILE.exists():
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []
def save_tasks(tasks):
    """Save tasks to file."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4)
def show_tasks(tasks, sort_by_priority=False):
    if not tasks:
        print("\nNo tasks yet. Add something!\n")
        return

    print("\nYour To-Do List:")
    view = list(tasks)
    if sort_by_priority:
        priority_order = {"high": 0, "medium": 1, "low": 2}
        view.sort(key=lambda t: priority_order.get(t.get("priority", "medium")))

    for idx, task in enumerate(view, start=1):
        status = "✔" if task["done"] else "·"
        print(f"{idx}. [{status}] {task['title']} (Priority: {task['priority']})")
    print()
def add_task(tasks):
    title = input("Task title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    priority = input("Priority (low/medium/high, default = medium): ").strip().lower()
    if priority not in ("low", "medium", "high"):
        priority = "medium"

    tasks.append({"title": title, "priority": priority, "done": False})
    print("Task added.")
def mark_done(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Task number to mark as done: "))
        tasks[num - 1]["done"] = True
        print("Task marked as completed.")
    except (ValueError, IndexError):
        print("Invalid task number.")
def edit_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Task number to edit: "))
        new_title = input("New title: ").strip()
        if new_title:
            tasks[num - 1]["title"] = new_title
            print("Task updated.")
        else:
            print("Title cannot be empty.")
    except (ValueError, IndexError):
        print("Invalid task number.")
def delete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Task number to delete: "))
        removed = tasks.pop(num - 1)
        print(f"Deleted task: {removed['title']}")
    except (ValueError, IndexError):
        print("Invalid task number.")

def toggle_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Task number to toggle (done/undone): "))
        tasks[num - 1]["done"] = not tasks[num - 1].get("done", False)
        state = "completed" if tasks[num - 1]["done"] else "not completed"
        print(f"Task marked as {state}.")
    except (ValueError, IndexError):
        print("Invalid task number.")

def clear_completed(tasks):
    before = len(tasks)
    tasks[:] = [t for t in tasks if not t.get("done")]
    removed = before - len(tasks)
    print(f"Removed {removed} completed task(s).")
def main():
    tasks = load_tasks()
    while True:
        print("=== TO-DO LIST APP ===")
        print("1. View tasks")
        print("2. Add task")
        print("3. Toggle task done/undone")
        print("4. Edit task")
        print("5. Delete task")
        print("6. Clear completed tasks")
        print("7. View sorted by priority")
        print("8. Exit")
        choice = input("Choose option (1-8): ").strip()
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            toggle_task(tasks)
        elif choice == "4":
            edit_task(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            clear_completed(tasks)
        elif choice == "7":
            show_tasks(tasks, sort_by_priority=True)
        elif choice == "8":
            save_tasks(tasks)
            print("Tasks saved. Goodbye.")
            break
        else:
            print("Invalid choice.")

        save_tasks(tasks)
        print()
if __name__ == "__main__":
    main()