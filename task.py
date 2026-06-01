from abc import ABC, abstractmethod
class Task(ABC):

    def __init__(self, title: str, deadline: str = ""):
        self._title = title
        self._deadline = deadline
        self._done = False

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        if not value or not value.strip():
            raise ValueError("Title cannot be empty.")
        self._title = value.strip()

    @property
    def deadline(self) -> str:
        return self._deadline

    @property
    def done(self) -> bool:
        return self._done

    def mark_done(self) -> None:
        self._done = True

    def mark_undone(self) -> None:
        self._done = False

    @abstractmethod
    def priority_label(self) -> str:
        pass

    @abstractmethod
    def color_code(self) -> str:
        pass

    def __str__(self) -> str:
        status = "[DONE]" if self._done else "[ ]"
        color = self.color_code()
        reset = "\033[0m"
        deadline_str = f"  (deadline: {self._deadline})" if self._deadline else ""
        return f"{color}{status} {self.priority_label():6} | {self._title}{deadline_str}{reset}"

    def to_dict(self) -> dict:
        return {
            "type": self.__class__.__name__,
            "title": self._title,
            "deadline": self._deadline,
            "done": str(self._done),
        }


class HighPriorityTask(Task):
    def priority_label(self) -> str:
        return "HIGH"

    def color_code(self) -> str:
        return "\033[91m"


class LowPriorityTask(Task):
    def priority_label(self) -> str:
        return "LOW"

    def color_code(self) -> str:
        return "\033[92m"


class NormalTask(Task):
    def priority_label(self) -> str:
        return "NORMAL"

    def color_code(self) -> str:
        return ""
