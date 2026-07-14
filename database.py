import json
from pathlib import Path


class Database:
    FILE_NAME = "data.json"

    @staticmethod
    def load_data():
        """Load all users from JSON file."""

        path = Path(Database.FILE_NAME)

        if not path.exists():
            with open(path, "w") as file:
                json.dump([], file, indent=4)
            return []

        try:
            with open(path, "r") as file:
                content = file.read()

                if not content.strip():
                    return []

                return json.loads(content)

        except json.JSONDecodeError:
            return []

    @staticmethod
    def save_data(data):
        """Save all users into JSON file."""

        with open(Database.FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)
