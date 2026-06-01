from task_manager import TaskManager
from task_factory import TaskFactory
from file_handler import FileHandler

def show_menu() -> None:
    print("\n=== TO-DO LIST ===")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Save to file")
    print("6. Load from file")
    print("7. Exit")


def add_task(manager: TaskManager) -> None:
    title = input("Enter task title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    print("Priority: 1 - High (Red), 2 - Low (Green), 3 - Normal")
    choice = input("Choose (""-3): ").strip()
    priority_map = {"1": "H", "2": "L", "3": "N"}
    priority = priority_map.get(choice, "N")
    deadline = input("Deadline type in a deadline or Enter to skip: ").strip()
    try:
        task = TaskFactory.create_task(priority, title, deadline)
        manager.add_task(task)
        print(f"Task '{title}' added!")
    except ValueError as e:
        print(f"Error: {e}")


def view_tasks(manager: TaskManager) -> None:
    if len(manager) == 0:
        print("No tasks yet!")
        return
    print("\nYour tasks:")
    for index, task in enumerate(manager.tasks, start=1):
        print(f"{index}. {task}")


def mark_done(manager: TaskManager) -> None:
    view_tasks(manager)
    if len(manager) == 0:
        return
    try:
        index = int(input("Enter task number to mark done: ")) - 1
        manager.mark_done(index)
        print("Marked as done!")
    except ValueError:
        print("Please enter a valid number.")
    except IndexError as e:
        print(f"Error: {e}")


def delete_task(manager: TaskManager) -> None:
    view_tasks(manager)
    if len(manager) == 0:
        return
    try:
        index = int(input("Enter task number to delete: ")) - 1
        removed = manager.remove_task(index)
        print(f"Deleted: {removed.title}")
    except ValueError:
        print("Please enter a valid number.")
    except IndexError as e:
        print(f"Error: {e}")


def main() -> None:
    manager = TaskManager(FileHandler("tasks.csv"))
    manager.load()
    if len(manager) > 0:
        print(f"Loaded {len(manager)} task(s) from file.")

    actions = {
        "1": lambda: add_task(manager),
        "2": lambda: view_tasks(manager),
        "3": lambda: mark_done(manager),
        "4": lambda: delete_task(manager),
        "5": lambda: (manager.save(), print("Saved to file.")),
        "6": lambda: (manager.load(), print(f"Loaded {len(manager)} task(s).")),
    }

    while True:
        show_menu()
        choice = input("Choose an option (1-7): ").strip()
        if choice == "7":
            manager.save()
            print("Saved and goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Try again (1-7).")


if __name__ == "__main__":
    main()
