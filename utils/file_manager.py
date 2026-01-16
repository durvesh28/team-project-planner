import json
import os
from typing import Dict


class FileManager:
    """
    Handles all file-based persistence for the application.
    Responsible for safely reading and writing JSON data.
    """

    DB_DIR = "db"

    @staticmethod
    def _ensure_db_dir_exists() -> None:
        """
        Ensures that the db directory exists.
        Creates it if it does not exist.
        """
        if not os.path.exists(FileManager.DB_DIR):
            os.makedirs(FileManager.DB_DIR)

    @staticmethod
    def _get_file_path(filename: str) -> str:
        """
        Returns the absolute path of a db file.
        """
        FileManager._ensure_db_dir_exists()
        return os.path.join(FileManager.DB_DIR, filename)

    @staticmethod
    def read_json(filename: str) -> Dict:
        """
        Reads a JSON file and returns its content as a dictionary.
        If the file does not exist, returns an empty dictionary.
        """
        file_path = FileManager._get_file_path(filename)

        if not os.path.exists(file_path):
            return {}

        with open(file_path, "r", encoding="utf-8") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                # If file is empty or corrupted, return empty dict
                return {}

    @staticmethod
    def write_json(filename: str, data: Dict) -> None:
        """
        Writes the given dictionary to a JSON file.
        Overwrites existing content.
        """
        file_path = FileManager._get_file_path(filename)

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)
