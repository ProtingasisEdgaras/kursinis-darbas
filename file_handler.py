import csv
import os
from typing import List
from task import Task
from task_factory import TaskFactory


class FileHandler:
    FIELDNAMES = ["type", "title", "deadline", "done"]

    def __init__(self, filename: str = "tasks.csv"):
        self._filename = filename

    @property
    def filename(self) -> str:
        return self._filename

    def save(self, tasks: List[Task]) -> None:
        with open(self._filename, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=self.FIELDNAMES)
            writer.writeheader()
            for task in tasks:
                writer.writerow(task.to_dict())

    def load(self) -> List[Task]:
        tasks: List[Task] = []
        if not os.path.exists(self._filename):
            return tasks
        with open(self._filename, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    tasks.append(TaskFactory.from_dict(row))
                except (ValueError, KeyError) as e:
                    print(f"Warning: skipping malformed row: {e}")
        return tasks
