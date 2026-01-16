import json
from typing import Dict, List

from utils.exceptions import InvalidInputException


def parse_json(request: str) -> Dict:
    """
    Safely parses a JSON string into a dictionary.
    Raises InvalidInputException if JSON is invalid.
    """
    if not request or not isinstance(request, str):
        raise InvalidInputException("Request must be a valid JSON string")

    try:
        return json.loads(request)
    except json.JSONDecodeError:
        raise InvalidInputException("Invalid JSON format")


def validate_required_fields(data: Dict, required_fields: List[str]) -> None:
    """
    Ensures all required fields are present in the data dictionary.
    """
    for field in required_fields:
        if field not in data:
            raise InvalidInputException(f"Missing required field: {field}")


def validate_string_length(field_name: str, value: str, max_length: int) -> None:
    """
    Validates that a string does not exceed the maximum allowed length.
    """
    if not isinstance(value, str):
        raise InvalidInputException(f"{field_name} must be a string")

    if len(value) > max_length:
        raise InvalidInputException(
            f"{field_name} can be at most {max_length} characters long"
        )


def validate_list_size(field_name: str, value: List, max_size: int) -> None:
    """
    Validates that a list does not exceed the maximum allowed size.
    """
    if not isinstance(value, list):
        raise InvalidInputException(f"{field_name} must be a list")

    if len(value) > max_size:
        raise InvalidInputException(
            f"{field_name} can contain at most {max_size} items"
        )


def validate_status(value: str, allowed_statuses: List[str]) -> None:
    """
    Validates that a status value is one of the allowed statuses.
    """
    if value not in allowed_statuses:
        raise InvalidInputException(
            f"Invalid status '{value}'. Allowed values: {allowed_statuses}"
        )
