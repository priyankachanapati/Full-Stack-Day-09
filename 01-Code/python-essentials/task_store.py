import json
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence


@dataclass
class Task:
    id: int
    title: str
    done: bool


def save_tasks(path: str | Path, tasks: Sequence[Task]) -> None:
    data = [{"id": task.id, "title": task.title, "done": task.done} for task in tasks]
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file)


def load_tasks(path: str | Path) -> list[Task]:
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    return [Task(id=item["id"], title=item["title"], done=item["done"]) for item in data]


if __name__ == "__main__":
    original = [Task(1, "Write report", False), Task(2, "Review notes", True)]
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as temp_file:
        temp_path = temp_file.name
    save_tasks(temp_path, original)
    for task in load_tasks(temp_path):
        print(task)
