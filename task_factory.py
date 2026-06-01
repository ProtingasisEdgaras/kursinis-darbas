from task import Task, HighPriorityTask, LowPriorityTask, NormalTask
class TaskFactory:
    _task_types = {
        "H": HighPriorityTask,
        "L": LowPriorityTask,
        "N": NormalTask,
    }

    @classmethod
    def create_task(cls, priority: str, title: str, deadline: str = "") -> Task:
        priority = priority.upper().strip()
        if priority not in cls._task_types:
            raise ValueError(
                f"Unknown priority '{priority}'. "
                f"Allowed values: {list(cls._task_types.keys())}"
            )
        return cls._task_types[priority](title=title, deadline=deadline)

    @classmethod
    def from_dict(cls, data: dict) -> Task:
        type_to_priority = {
            "HighPriorityTask": "H",
            "LowPriorityTask": "L",
            "NormalTask": "N",
        }
        priority = type_to_priority.get(data.get("type", "NormalTask"), "N")
        task = cls.create_task(
            priority=priority,
            title=data["title"],
            deadline=data.get("deadline", ""),
        )
        if data.get("done", "False") == "True":
            task.mark_done()
        return task
