import json
from impl.user_api import UserAPI
from impl.team_api import TeamAPI
from impl.project_board_api import ProjectBoardAPI
from utils.exceptions import (
    InvalidInputException,
    NotFoundException,
    ConflictException,
    PermissionException
)

user_api = UserAPI()
team_api = TeamAPI()
board_api = ProjectBoardAPI()

print("\n================ USER API TESTS ================\n")

# 1. Create users
u1 = json.loads(user_api.create_user(
    '{"name":"john_doe","display_name":"John"}'
))
u2 = json.loads(user_api.create_user(
    '{"name":"alice","display_name":"Alice"}'
))
u3 = json.loads(user_api.create_user(
    '{"name":"bob","display_name":"Bob"}'
))

john_id = u1["id"]
alice_id = u2["id"]
bob_id = u3["id"]

print("Users created:", john_id, alice_id, bob_id)

# 2. Duplicate username (should fail)
try:
    user_api.create_user('{"name":"john_doe","display_name":"Duplicate"}')
except ConflictException as e:
    print("Duplicate user test passed:", e)

# 3. List users
print("List users:", user_api.list_users())

# 4. Describe user
print("Describe John:", user_api.describe_user(
    json.dumps({"id": john_id})
))

# 5. Update display name
print("Update display name:", user_api.update_user(
    json.dumps({
        "id": john_id,
        "user": {"display_name": "John Updated"}
    })
))

# 6. Attempt to update username (should fail)
try:
    user_api.update_user(json.dumps({
        "id": john_id,
        "user": {"name": "new_name"}
    }))
except InvalidInputException as e:
    print("Username immutability test passed:", e)

print("\n================ TEAM API TESTS ================\n")

# 7. Create team
team = json.loads(team_api.create_team(
    json.dumps({
        "name": "Backend Team",
        "description": "Handles backend",
        "admin": john_id
    })
))
team_id = team["id"]
print("Team created:", team_id)

# 8. Duplicate team name (should fail)
try:
    team_api.create_team(json.dumps({
        "name": "Backend Team",
        "description": "Duplicate",
        "admin": john_id
    }))
except ConflictException as e:
    print("Duplicate team name test passed:", e)

# 9. Add users to team
print("Add users:",
      team_api.add_users_to_team(json.dumps({
          "id": team_id,
          "users": [alice_id, bob_id]
      }))
)

# 10. Add more than 50 users (should fail)
try:
    team_api.add_users_to_team(json.dumps({
        "id": team_id,
        "users": [f"user{i}" for i in range(51)]
    }))
except InvalidInputException as e:
    print("Max users cap test passed:", e)

# 11. List team users
print("Team users:", team_api.list_team_users(
    json.dumps({"id": team_id})
))

# 12. Remove user
print("Remove user:",
      team_api.remove_users_from_team(json.dumps({
          "id": team_id,
          "users": [bob_id]
      }))
)

# 13. Remove admin (should fail)
try:
    team_api.remove_users_from_team(json.dumps({
        "id": team_id,
        "users": [john_id]
    }))
except PermissionException as e:
    print("Admin removal restriction passed:", e)

print("\n================ BOARD & TASK API TESTS ================\n")

# 14. Create board
board = json.loads(board_api.create_board(
    json.dumps({
        "name": "Sprint 1",
        "description": "First sprint",
        "team_id": team_id
    })
))
board_id = board["id"]
print("Board created:", board_id)

# 15. Duplicate board name (should fail)
try:
    board_api.create_board(json.dumps({
        "name": "Sprint 1",
        "description": "Duplicate",
        "team_id": team_id
    }))
except ConflictException as e:
    print("Duplicate board name test passed:", e)

# 16. Add tasks
task1 = json.loads(board_api.add_task(json.dumps({
    "board_id": board_id,
    "title": "Design API",
    "description": "Design endpoints",
    "user_id": john_id
})))
task2 = json.loads(board_api.add_task(json.dumps({
    "board_id": board_id,
    "title": "Implement Service",
    "description": "Business logic",
    "user_id": alice_id
})))

task1_id = task1["id"]
task2_id = task2["id"]

print("Tasks created:", task1_id, task2_id)

# 17. Duplicate task title (should fail)
try:
    board_api.add_task(json.dumps({
        "board_id": board_id,
        "title": "Design API",
        "description": "Duplicate",
        "user_id": john_id
    }))
except ConflictException as e:
    print("Duplicate task title test passed:", e)

# 18. Update task status
print("Update task status:",
      board_api.update_task_status(json.dumps({
          "id": task1_id,
          "status": "IN_PROGRESS"
      }))
)

print("Complete task:",
      board_api.update_task_status(json.dumps({
          "id": task1_id,
          "status": "COMPLETE"
      }))
)

# 19. Close board with incomplete tasks (should fail)
try:
    board_api.close_board(json.dumps({"id": board_id}))
except InvalidInputException as e:
    print("Board close constraint passed:", e)

# 20. Complete remaining task
board_api.update_task_status(json.dumps({
    "id": task2_id,
    "status": "COMPLETE"
}))

# 21. Close board successfully
print("Close board:",
      board_api.close_board(json.dumps({"id": board_id}))
)

# 22. Add task to closed board (should fail)
try:
    board_api.add_task(json.dumps({
        "board_id": board_id,
        "title": "Post Close Task",
        "description": "Should fail",
        "user_id": john_id
    }))
except InvalidInputException as e:
    print("Closed board task add restriction passed:", e)

# 23. Export board
print("Export board:",
      board_api.export_board(json.dumps({"id": board_id}))
)

print("\n================ ALL TESTS COMPLETED SUCCESSFULLY ================\n")
