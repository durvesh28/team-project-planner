import uuid
from datetime import datetime
from typing import Dict, List

from user_base import UserBase
from utils.file_manager import FileManager
from utils.validators import (
    parse_json,
    validate_required_fields,
    validate_string_length,
)
from utils.exceptions import (
    InvalidInputException,
    NotFoundException,
    ConflictException,
)


class UserAPI(UserBase):
    """
    Concrete implementation of UserBase.
    Handles all user-related operations.
    """

    USERS_FILE = "users.json"
    TEAMS_FILE = "teams.json"

    
    # Create a user
    def create_user(self, request: str) -> str:
        data = parse_json(request)

        validate_required_fields(data, ["name", "display_name"])
        validate_string_length("name", data["name"], 64)
        validate_string_length("display_name", data["display_name"], 64)

        users = FileManager.read_json(self.USERS_FILE)

        # Enforce unique username
        for user in users.values():
            if user["name"] == data["name"]:
                raise ConflictException("User name must be unique")

        user_id = str(uuid.uuid4())
        creation_time = datetime.utcnow().isoformat()

        users[user_id] = {
            "id": user_id,
            "name": data["name"],
            "display_name": data["display_name"],
            "description": "",
            "creation_time": creation_time,
        }

        FileManager.write_json(self.USERS_FILE, users)

        return f'{{"id": "{user_id}"}}'

    
    # List all users
    def list_users(self) -> str:
        users = FileManager.read_json(self.USERS_FILE)

        response: List[Dict] = []
        for user in users.values():
            response.append(
                {
                    "name": user["name"],
                    "display_name": user["display_name"],
                    "creation_time": user["creation_time"],
                }
            )

        return str(response).replace("'", '"')

    
    # Describe a user
    def describe_user(self, request: str) -> str:
        data = parse_json(request)
        validate_required_fields(data, ["id"])

        users = FileManager.read_json(self.USERS_FILE)
        user = users.get(data["id"])

        if not user:
            raise NotFoundException("User not found")

        response = {
            "name": user["name"],
            "description": user["description"],
            "creation_time": user["creation_time"],
        }

        return str(response).replace("'", '"')

    
    # Update a user
    def update_user(self, request: str) -> str:
        data = parse_json(request)
        validate_required_fields(data, ["id", "user"])

        users = FileManager.read_json(self.USERS_FILE)
        user = users.get(data["id"])

        if not user:
            raise NotFoundException("User not found")

        updated_data = data["user"]

        # Username cannot be updated
        if "name" in updated_data and updated_data["name"] != user["name"]:
            raise InvalidInputException("User name cannot be updated")

        if "display_name" in updated_data:
            validate_string_length(
                "display_name", updated_data["display_name"], 128
            )
            user["display_name"] = updated_data["display_name"]

        users[data["id"]] = user
        FileManager.write_json(self.USERS_FILE, users)

        return "{}"

    # Get teams of a user
    def get_user_teams(self, request: str) -> str:
        data = parse_json(request)
        validate_required_fields(data, ["id"])

        users = FileManager.read_json(self.USERS_FILE)
        if data["id"] not in users:
            raise NotFoundException("User not found")

        teams = FileManager.read_json(self.TEAMS_FILE)

        response: List[Dict] = []
        for team in teams.values():
            if data["id"] in team.get("users", []):
                response.append(
                    {
                        "name": team["name"],
                        "description": team["description"],
                        "creation_time": team["creation_time"],
                    }
                )

        return str(response).replace("'", '"')
