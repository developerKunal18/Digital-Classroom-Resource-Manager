import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_data(filename):
    """Load JSON data, creating the file if it does not exist."""
    DATA_DIR.mkdir(exist_ok=True)
    file_path = DATA_DIR / filename

    if not file_path.exists():
        save_data(filename, [])
        return []

    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError(f"{filename} must contain a JSON list.")

        return data

    except json.JSONDecodeError as error:
        raise ValueError(f"{filename} contains invalid JSON.") from error


def save_data(filename, data):
    """Save records to a JSON file."""
    DATA_DIR.mkdir(exist_ok=True)
    file_path = DATA_DIR / filename

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
