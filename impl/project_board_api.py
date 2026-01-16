import uuid
import os
from datetime import datetime
from typing import Dict, List

from project_board_base import ProjectBoardBase
from utils.file_manager import FileManager
from utils.validators import (
    parse_json,
    validate_required_fields,
    validate_string_length,
    validate_status,
)
from utils.exceptions import (
    InvalidInputException,
    NotFoundException,
    ConflictException,
)


class ProjectBoardAPI(ProjectBoardBase):
    """
    Concrete implementation of ProjectBoardBase.
    Manages project boards and tasks.
    """

    BOARDS_FILE = "boards.json"
    TASKS_FILE = "tasks.json"
    TEAMS_FILE = "teams.json"
    USERS_FILE = "users.json"

    BOARD_STATUS_OPEN = "OPEN"
    BOARD_STATUS_CLOSED = "CLOSED"

    TASK_STATUSES = ["OPEN", "IN_PROGRESS", "COMPLETE"]

    # Create a board
    def create_board(self, request: str):
        data = parse_json(request)
        validate_required_fields(data, ["name", "description", "team_id"])

        validate_string_length("name", data["name"], 64)
        validate_string_length("description", data["description"], 128)

        teams = FileManager.read_json(self.TEAMS_FILE)
        if data["team_id"] not in teams:
            raise NotFoundException("Team does not exist")

        boards = FileManager.read_json(self.BOARDS_FILE)

        # Board name must be unique per team
        for board in boards.values():
            if (
                board["team_id"] == data["team_id"]
                and board["name"] == data["name"]
            ):
                raise ConflictException(
                    "Board name must be unique for a team"
                )

        board_id = str(uuid.uuid4())
        creation_time = datetime.utcnow().isoformat()

        boards[board_id] = {
            "id": board_id,
            "team_id": data["team_id"],
            "name": data["name"],
            "description": data["description"],
            "status": self.BOARD_STATUS_OPEN,
            "creation_time": creation_time,
            "end_time": None,
            "tasks": [],
        }

        FileManager.write_json(self.BOARDS_FILE, boards)

        return f'{{"id": "{board_id}"}}'

    
    # Close a board
    def close_board(self, request: str) -> str:
        data = parse_json(request)
        validate_required_fields(data, ["id"])

        boards = FileManager.read_json(self.BOARDS_FILE)
        board = boards.get(data["id"])

        if not board:
            raise NotFoundException("Board not found")

        if board["status"] == self.BOARD_STATUS_CLOSED:
            raise InvalidInputException("Board is already closed")

        tasks = FileManager.read_json(self.TASKS_FILE)

        for task_id in board["tasks"]:
            task = tasks.get(task_id)
            if task and task["status"] != "COMPLETE":
                raise InvalidInputException(
                    "All tasks must be COMPLETE to close the board"
                )

        board["status"] = self.BOARD_STATUS_CLOSED
        board["end_time"] = datetime.utcnow().isoformat()

        boards[data["id"]] = board
        FileManager.write_json(self.BOARDS_FILE, boards)

        return "{}"


    # Add task to board
    def add_task(self, request: str) -> str:
        data = parse_json(request)
        validate_required_fields(
            data, ["board_id", "title", "description", "user_id"]
        )

        validate_string_length("title", data["title"], 64)
        validate_string_length("description", data["description"], 128)

        boards = FileManager.read_json(self.BOARDS_FILE)
        board = boards.get(data["board_id"])

        if not board:
            raise NotFoundException("Board not found")

        if board["status"] != self.BOARD_STATUS_OPEN:
            raise InvalidInputException("Cannot add task to a closed board")

        tasks = FileManager.read_json(self.TASKS_FILE)

        # Task title must be unique per board
        for task_id in board["tasks"]:
            if tasks[task_id]["title"] == data["title"]:
                raise ConflictException(
                    "Task title must be unique for a board"
                )

        teams = FileManager.read_json(self.TEAMS_FILE)
        team = teams.get(board["team_id"])

        if data["user_id"] not in team["users"]:
            raise InvalidInputException(
                "Task user must belong to the team"
            )

        task_id = str(uuid.uuid4())
        creation_time = datetime.utcnow().isoformat()

        tasks[task_id] = {
            "id": task_id,
            "board_id": data["board_id"],
            "title": data["title"],
            "description": data["description"],
            "user_id": data["user_id"],
            "status": "OPEN",
            "creation_time": creation_time,
        }

        board["tasks"].append(task_id)

        FileManager.write_json(self.TASKS_FILE, tasks)
        FileManager.write_json(self.BOARDS_FILE, boards)

        return f'{{"id": "{task_id}"}}'

    
    # Update task status
    def update_task_status(self, request: str):
        data = parse_json(request)
        validate_required_fields(data, ["id", "status"])

        validate_status(data["status"], self.TASK_STATUSES)

        tasks = FileManager.read_json(self.TASKS_FILE)
        task = tasks.get(data["id"])

        if not task:
            raise NotFoundException("Task not found")

        task["status"] = data["status"]
        tasks[data["id"]] = task

        FileManager.write_json(self.TASKS_FILE, tasks)

        return "{}"


    # List all open boards for a team
    def list_boards(self, request: str) -> str:
        data = parse_json(request)
        validate_required_fields(data, ["id"])

        boards = FileManager.read_json(self.BOARDS_FILE)

        response: List[Dict] = []
        for board in boards.values():
            if (
                board["team_id"] == data["id"]
                and board["status"] == self.BOARD_STATUS_OPEN
            ):
                response.append(
                    {
                        "id": board["id"],
                        "name": board["name"],
                    }
                )

        return str(response).replace("'", '"')

    
    # Export board
    def export_board(self, request: str) -> str:
        data = parse_json(request)
        validate_required_fields(data, ["id"])

        boards = FileManager.read_json(self.BOARDS_FILE)
        board = boards.get(data["id"])

        if not board:
            raise NotFoundException("Board not found")

        tasks = FileManager.read_json(self.TASKS_FILE)
        users = FileManager.read_json(self.USERS_FILE)

        os.makedirs("out", exist_ok=True)
        filename = f"board_{board['id']}.txt"
        file_path = os.path.join("out", filename)

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(f"Board Name: {board['name']}\n")
            file.write(f"Description: {board['description']}\n")
            file.write(f"Status: {board['status']}\n\n")

            file.write("Tasks:\n")
            for task_id in board["tasks"]:
                task = tasks.get(task_id)
                user = users.get(task["user_id"], {})
                file.write(
                    f"- [{task['status']}] {task['title']} "
                    f"(Assigned to: {user.get('display_name', 'Unknown')})\n"
                )

        return f'{{"out_file": "{filename}"}}'
