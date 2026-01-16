import uuid
from datetime import datetime
from typing import Dict, List

from team_base import TeamBase
from utils.file_manager import FileManager
from utils.validators import (
    parse_json,
    validate_required_fields,
    validate_string_length,
    validate_list_size,
)
from utils.exceptions import (
    InvalidInputException,
    NotFoundException,
    ConflictException,
    PermissionException,
)


class TeamAPI(TeamBase):
    """
    Concrete implementation of TeamBase.
    Handles all team-related operations.
    """

    TEAMS_FILE = "teams.json"
    USERS_FILE = "users.json"

    
    # Create a team
    def create_team(self, request: str) -> str:
        data = parse_json(request)

        validate_required_fields(data, ["name", "description", "admin"])
        validate_string_length("name", data["name"], 64)
        validate_string_length("description", data["description"], 128)

        users = FileManager.read_json(self.USERS_FILE)
        if data["admin"] not in users:
            raise NotFoundException("Admin user does not exist")

        teams = FileManager.read_json(self.TEAMS_FILE)

        # Enforce unique team name
        for team in teams.values():
            if team["name"] == data["name"]:
                raise ConflictException("Team name must be unique")

        team_id = str(uuid.uuid4())
        creation_time = datetime.utcnow().isoformat()

        teams[team_id] = {
            "id": team_id,
            "name": data["name"],
            "description": data["description"],
            "admin": data["admin"],
            "users": [data["admin"]],
            "creation_time": creation_time,
        }

        FileManager.write_json(self.TEAMS_FILE, teams)

        return f'{{"id": "{team_id}"}}'


    # List all teams
    def list_teams(self) -> str:
        teams = FileManager.read_json(self.TEAMS_FILE)

        response: List[Dict] = []
        for team in teams.values():
            response.append(
                {
                    "name": team["name"],
                    "description": team["description"],
                    "creation_time": team["creation_time"],
                    "admin": team["admin"],
                }
            )

        return str(response).replace("'", '"')

    # Describe a team
    def describe_team(self, request: str) -> str:
        data = parse_json(request)
        validate_required_fields(data, ["id"])

        teams = FileManager.read_json(self.TEAMS_FILE)
        team = teams.get(data["id"])

        if not team:
            raise NotFoundException("Team not found")

        response = {
            "name": team["name"],
            "description": team["description"],
            "creation_time": team["creation_time"],
            "admin": team["admin"],
        }

        return str(response).replace("'", '"')

    # -----------------------------
    # Update a team
    # -----------------------------
    def update_team(self, request: str) -> str:
        data = parse_json(request)
        validate_required_fields(data, ["id", "team"])

        teams = FileManager.read_json(self.TEAMS_FILE)
        team = teams.get(data["id"])

        if not team:
            raise NotFoundException("Team not found")

        updated_data = data["team"]

        # Update name (must remain unique)
        if "name" in updated_data:
            validate_string_length("name", updated_data["name"], 64)
            for tid, t in teams.items():
                if t["name"] == updated_data["name"] and tid != data["id"]:
                    raise ConflictException("Team name must be unique")
            team["name"] = updated_data["name"]

        # Update description
        if "description" in updated_data:
            validate_string_length(
                "description", updated_data["description"], 128
            )
            team["description"] = updated_data["description"]

        # Update admin
        if "admin" in updated_data:
            users = FileManager.read_json(self.USERS_FILE)
            if updated_data["admin"] not in users:
                raise NotFoundException("Admin user does not exist")

            if updated_data["admin"] not in team["users"]:
                team["users"].append(updated_data["admin"])

            team["admin"] = updated_data["admin"]

        teams[data["id"]] = team
        FileManager.write_json(self.TEAMS_FILE, teams)

        return "{}"


    # Add users to team
    def add_users_to_team(self, request: str):
        data = parse_json(request)
        validate_required_fields(data, ["id", "users"])
        validate_list_size("users", data["users"], 50)

        teams = FileManager.read_json(self.TEAMS_FILE)
        team = teams.get(data["id"])

        if not team:
            raise NotFoundException("Team not found")

        users = FileManager.read_json(self.USERS_FILE)

        for user_id in data["users"]:
            if user_id not in users:
                raise NotFoundException(f"User {user_id} does not exist")
            if user_id not in team["users"]:
                team["users"].append(user_id)

        teams[data["id"]] = team
        FileManager.write_json(self.TEAMS_FILE, teams)

        return "{}"


    # Remove users from team
    def remove_users_from_team(self, request: str):
        data = parse_json(request)
        validate_required_fields(data, ["id", "users"])
        validate_list_size("users", data["users"], 50)

        teams = FileManager.read_json(self.TEAMS_FILE)
        team = teams.get(data["id"])

        if not team:
            raise NotFoundException("Team not found")

        for user_id in data["users"]:
            if user_id == team["admin"]:
                raise PermissionException("Cannot remove team admin")
            if user_id in team["users"]:
                team["users"].remove(user_id)

        teams[data["id"]] = team
        FileManager.write_json(self.TEAMS_FILE, teams)

        return "{}"


    # List users of a team
    def list_team_users(self, request: str):
        data = parse_json(request)
        validate_required_fields(data, ["id"])

        teams = FileManager.read_json(self.TEAMS_FILE)
        team = teams.get(data["id"])

        if not team:
            raise NotFoundException("Team not found")

        users = FileManager.read_json(self.USERS_FILE)

        response: List[Dict] = []
        for user_id in team["users"]:
            user = users.get(user_id)
            if user:
                response.append(
                    {
                        "id": user["id"],
                        "name": user["name"],
                        "display_name": user["display_name"],
                    }
                )

        return str(response).replace("'", '"')
