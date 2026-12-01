import json  # Provides JSON encoding and decoding.
import tempfile  # Creates a temporary file for the demo.
from dataclasses import dataclass  # Builds the Task data class.
from pathlib import Path  # Allows str or Path arguments.
from typing import Sequence  # Types read-only task collections.


class TaskFileError(Exception):  # Reports invalid JSON in a task file.
    """Raised when a task file exists but contains invalid JSON."""  # Documents the error.


@dataclass  # Generates equality and representation methods.
class Task:  # Represents one saved task.
    id: int  # Unique task identifier.
    title: str  # Human-readable task title.
    done: bool  # Whether the task is complete.


def save_tasks(path: str | Path, tasks: Sequence[Task]) -> None:  # Writes tasks as JSON.
    data = [  # Starts the list of serialized tasks.
        {"id": task.id, "title": task.title, "done": task.done}  # Serializes one task.
        for task in tasks  # Iterates over the given tasks.
    ]  # Finishes the serialized list.
    with open(path, "w", encoding="utf-8") as file:  # Opens the target for writing.
        json.dump(data, file)  # Writes JSON to the file.


# CHANGED: a corrupted file must not look like an empty task list
def load_tasks(path: str | Path) -> list[Task]:  # Reads tasks from a JSON file.
    try:  # Guards the file read and parse.
        with open(path, encoding="utf-8") as file:  # Opens the file for reading.
            data = json.load(file)  # Parses the JSON contents.
    except FileNotFoundError:  # Treats a missing file as no tasks.
        return []  # Returns an empty task list.
    except json.JSONDecodeError as error:  # Catches invalid JSON.
        location = f"line {error.lineno}, column {error.colno}"  # Describes the error position.
        message = f"Invalid task file {path}: {error.msg} ({location})"  # Builds a clear message.
        raise TaskFileError(message) from error  # Raises with the JSON error as cause.
    tasks = [  # Starts the list of parsed tasks.
        Task(id=item["id"], title=item["title"], done=item["done"])  # Builds one Task.
        for item in data  # Iterates over each parsed record.
    ]  # Finishes the parsed list.
    return tasks  # Returns the parsed task list.


if __name__ == "__main__":  # Runs the demo when executed directly.
    original = [  # Creates sample tasks.
        Task(1, "Write report", False),  # Adds an unfinished task.
        Task(2, "Review notes", True),  # Adds a finished task.
    ]  # Finishes the sample tasks.
    with tempfile.NamedTemporaryFile(  # Makes a temp file.
        suffix=".json", delete=False  # Keeps the file after the block.
    ) as temp_file:  # Names the open file handle.
        temp_path = temp_file.name  # Gets the temporary file path.
    save_tasks(temp_path, original)  # Writes sample tasks to disk.
    for task in load_tasks(temp_path):  # Reads each saved task.
        print(task)  # Displays the task.
