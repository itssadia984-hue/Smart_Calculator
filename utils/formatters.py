"""Formatting helpers for display and history entries."""

from __future__ import annotations

from datetime import datetime
from typing import Any
from uuid import uuid4

from calculator.operations import Operation


def format_number(value: float | int) -> str:
    """Format a number for user-friendly display.

    - Removes unnecessary trailing zeros.
    - Avoids displaying '-0'.
    - Uses a readable representation for large/small values.
    """
    number = float(value)

    # Normalize negative zero.
    if number == 0.0:
        number = 0.0

    # Use fixed formatting for common ranges, scientific for extreme values.
    abs_value = abs(number)
    if abs_value != 0 and (abs_value >= 1e12 or abs_value < 1e-6):
        formatted = f"{number:.10g}"
    else:
        formatted = f"{number:.12f}".rstrip("0").rstrip(".")

    if formatted in {"-0", ""}:
        return "0"
    return formatted


def format_expression(num1: float, num2: float, operation: str, result: float) -> str:
    """Build a readable calculation expression."""
    symbol = Operation.symbol(operation)
    return (
        f"{format_number(num1)} {symbol} {format_number(num2)} = {format_number(result)}"
    )


def get_current_timestamp() -> str:
    """Return a human-readable local timestamp."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def build_history_entry(num1: float, num2: float, operation: str, result: float) -> dict[str, Any]:
    """Create a consistent history record for a successful calculation."""
    return {
        "id": uuid4().hex[:8],
        "num1": num1,
        "num2": num2,
        "num1_display": format_number(num1),
        "num2_display": format_number(num2),
        "operation": operation,
        "operation_label": Operation.label(operation),
        "symbol": Operation.symbol(operation),
        "result": result,
        "result_display": format_number(result),
        "expression": format_expression(num1, num2, operation, result),
        "timestamp": get_current_timestamp(),
    }
