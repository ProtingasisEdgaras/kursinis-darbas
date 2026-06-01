from typing import List, Optional
from task import Task
from file_handler import FileHandler


class TaskManager:
    _instance: Optional["TaskManager"] = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, file_handler: Optional[FileHandler] = None):
        if hasattr(self, "_initialized") and self._initialized:
            return
        self._tasks: List[Task] = []
        self._file_handler = file_handler if file_handler else FileHandler()
        self._initialized = True

    @classmethod
    def reset_instance(cls) -> None:
        """Reset singleton (used in tests)."""
        cls._instance = None

    @property
    def tasks(self) -> List[Task]:
        return list(self._tasks)

    def add_task(self, task: Task) -> None:
        if not isinstance(task, Task):
            raise TypeError("Only Task objects can be added.")
        self._tasks.append(task)

    def remove_task(self, index: int) -> Task:
        if not 0 <= index < len(self._tasks):
            raise IndexError(f"Task index {index} out of range.")
        return self._tasks.pop(index)

    def mark_done(self, index: int) -> None:
        if not 0 <= index < len(self._tasks):
            raise IndexError(f"Task index {index} out of range.")
        self._tasks[index].mark_done()

    def clear(self) -> None:
        self._tasks.clear()

    def save(self) -> None:
        self._file_handler.save(self._tasks)

    def load(self) -> None:
        self._tasks = self._file_handler.load()

    def __len__(self) -> int:
        return len(self._tasks)
