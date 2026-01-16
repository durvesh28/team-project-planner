class ProjectPlannerException(Exception):
    """
    Base exception class for the project planner application.
    All custom exceptions should inherit from this class.
    """
    pass


class InvalidInputException(ProjectPlannerException):
    """
    Raised when the input JSON is invalid, missing required fields,
    or violates input constraints.
    """
    pass


class NotFoundException(ProjectPlannerException):
    """
    Raised when a requested resource (user, team, board, task)
    does not exist.
    """
    pass


class ConflictException(ProjectPlannerException):
    """
    Raised when a resource conflict occurs, such as:
    - Duplicate user name
    - Duplicate team name
    - Duplicate board or task title
    """
    pass


class PermissionException(ProjectPlannerException):
    """
    Raised when an operation is not allowed due to permission issues,
    such as removing a team admin or assigning a task to a non-team user.
    """
    pass
