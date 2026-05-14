import json
import sys
from dataclasses import dataclass
from pathlib import Path
from datetime import datetime


TASKS_FILE = Path("donetrail.json")


class TaskNotFoundError(Exception):
    pass


@dataclass
class Task:
    id: int
    title: str
    done: bool
    created_at: str


class TaskManager:
    def __init__(self, file_path: Path):
        self.file_path = file_path
        self.tasks = self.load_tasks()

    def load_tasks(self) -> list[Task]:
        if self.file_path.exists():
            with self.file_path.open("r", encoding="utf-8") as file:
                tasks_data = json.load(file)
                return [Task(**task) for task in tasks_data]

        return []

    def save_tasks(self) -> None:
        tasks_data = [
            {
                "id": task.id,
                "title": task.title,
                "done": task.done,
                "created_at": task.created_at,
            }
            for task in self.tasks
        ]

        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(tasks_data, file, indent=2, ensure_ascii=False)

    def add_task(self, title: str) -> None:
        new_id = max([task.id for task in self.tasks], default=0) + 1
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        task = Task(
            id=new_id,
            title=title,
            done=False,
            created_at=now,
        )

        self.tasks.append(task)
        self.save_tasks()

        print(f"Added: {title} (ID: {new_id})")

    def list_tasks(self) -> None:
        if not self.tasks:
            print("No tasks found.")
            return

        for task in self.tasks:
            check = "[x]" if task.done else "[ ]"
            print(f"{task.id}. {check} {task.title} | created: {task.created_at}")

    def mark_done(self, task_id: int) -> None:
        for task in self.tasks:
            if task.id == task_id:
                task.done = True
                self.save_tasks()
                print(f"Task {task_id} marked as done.")
                return

        raise TaskNotFoundError(f"Task with id {task_id} not found.")

    def delete_task(self, task_id: int) -> None:
        for index, task in enumerate(self.tasks):
            if task.id == task_id:
                deleted_task = self.tasks.pop(index)
                self.save_tasks()
                print(f"Deleted: {deleted_task.title}")
                return

        raise TaskNotFoundError(f"Task with id {task_id} not found.")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python donetrail.py [add|list|done|delete] [arguments]")
        sys.exit(1)

    manager = TaskManager(TASKS_FILE)
    command = sys.argv[1]

    try:
        if command == "add":
            if len(sys.argv) < 3:
                print("Error: Please provide a task title")
                sys.exit(1)

            title = " ".join(sys.argv[2:])
            manager.add_task(title)

        elif command == "list":
            manager.list_tasks()

        elif command == "done":
            if len(sys.argv) < 3:
                print("Error: Please provide a task ID")
                sys.exit(1)

            task_id = int(sys.argv[2])
            manager.mark_done(task_id)

        elif command == "delete":
            if len(sys.argv) < 3:
                print("Error: Please provide a task ID")
                sys.exit(1)

            task_id = int(sys.argv[2])
            manager.delete_task(task_id)

        else:
            print(f"Unknown command: {command}")
            print("Available commands: add, list, done, delete")

    except TaskNotFoundError as error:
        print(f"Error: {error}")

    except ValueError:
        print("Error: ID must be a number")

    except json.JSONDecodeError:
        print("Error: donetrail.json is corrupted or has invalid JSON")

    except Exception as error:
        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()