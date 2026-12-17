"""Input validation helpers for the Smart Calculator."""

from __future__ import annotations

from typing import Any

from calculator.operations import Operation


class ValidationError(ValueError):
    """Raised when user input is invalid."""


def _is_missing(value: Any) -> bool:
    """Return True when a value is effectively missing."""
    return value is None or (isinstance(value, str) and value.strip() == "")


def validate_number(value: Any, field_name: str) -> float:
    """Validate and convert a value to a float.

    Args:
        value: The raw input value.
        field_name: Friendly field name for error messages.

    Returns:
        The validated number as a float.

    Raises:
        ValidationError: If the value is missing or not numeric.
    """
    if _is_missing(value):
        raise ValidationError(f"Please enter a valid number for {field_name}.")

    # bool is a subclass of int in Python; reject it as an explicit numeric input.
    if isinstance(value, bool):
        raise ValidationError(f"Please enter a valid number for {field_name}.")

    if isinstance(value, (int, float)):
        return float(value)

    if isinstance(value, str):
        try:
            return float(value.strip())
        except ValueError as exc:
            raise ValidationError(f"Please enter a valid number for {field_name}.") from exc

    raise ValidationError(f"Please enter a valid number for {field_name}.")


def validate_operation(operation: Any) -> str:
    """Validate that the selected operation is supported."""
    if _is_missing(operation):
        raise ValidationError("Please select an operation.")

    if operation not in Operation.all():
        raise ValidationError("Selected operation is not supported. Please choose a valid option.")

    return str(operation)


def validate_divisor(operation: str, divisor: float) -> None:
    """Prevent division by zero."""
    if operation == Operation.DIVIDE and divisor == 0:
        raise ValidationError("Cannot divide by zero. Please enter a non-zero second number.")


def validate_inputs(num1_raw: Any, num2_raw: Any, operation_raw: Any) -> dict[str, Any]:
    """Validate calculator inputs and return cleaned values.

    Returns:
        A dictionary with keys: num1, num2, operation.

    Raises:
        ValidationError: If any input is invalid.
    """
    operation = validate_operation(operation_raw)
    num1 = validate_number(num1_raw, "Number 1")
    num2 = validate_number(num2_raw, "Number 2")
    validate_divisor(operation, num2)

    return {
        "num1": num1,
        "num2": num2,
        "operation": operation,
    }
