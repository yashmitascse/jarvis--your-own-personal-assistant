import json
from pathlib import Path

MEMORY_FILE = Path("memory") / "conversation.json"


def load_memory():

    MEMORY_FILE.parent.mkdir(exist_ok=True)

    if not MEMORY_FILE.exists():
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


def save_memory(messages):

    MEMORY_FILE.parent.mkdir(exist_ok=True)

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(messages, file, indent=4, ensure_ascii=False)


def clear_memory():

    save_memory([])