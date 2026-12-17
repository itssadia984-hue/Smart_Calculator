"""Core calculator logic.

This module contains the Calculator class, which performs the four supported
arithmetic operations. It is intentionally independent from Streamlit so the
logic can be reused or tested separately.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Union

Number = Union[int, float]


class CalculationError(ValueError):
    """Raised when a calculation cannot be performed."""


@dataclass(frozen=True)
class Operation:
    """Supported calculator operations."""

    ADD = "Add"
    SUBTRACT = "Subtract"
    MULTIPLY = "Multiply"
    DIVIDE = "Divide"

    @classmethod
    def all(cls) -> tuple[str, str, str, str]:
        """Return all supported operation names."""
        return (cls.ADD, cls.SUBTRACT, cls.MULTIPLY, cls.DIVIDE)

    @classmethod
    def symbol(cls, operation: str) -> str:
        """Return the display symbol for an operation."""
        symbols = {
            cls.ADD: "+",
            cls.SUBTRACT: "-",
            cls.MULTIPLY: "×",
            cls.DIVIDE: "÷",
        }
        if operation not in symbols:
            raise CalculationError(f"Unsupported operation: {operation}")
        return symbols[operation]

    @classmethod
    def label(cls, operation: str) -> str:
        """Return a human-friendly label for an operation."""
        labels = {
            cls.ADD: "Addition (+)",
            cls.SUBTRACT: "Subtraction (-)",
            cls.MULTIPLY: "Multiplication (×)",
            cls.DIVIDE: "Division (÷)",
        }
        if operation not in labels:
            raise CalculationError(f"Unsupported operation: {operation}")
        return labels[operation]


class Calculator:
    """A simple calculator that supports the four core arithmetic operations."""

    def add(self, a: Number, b: Number) -> float:
        """Return the sum of two numbers."""
        return float(a + b)

    def subtract(self, a: Number, b: Number) -> float:
        """Return the difference of two numbers (a - b)."""
        return float(a - b)

    def multiply(self, a: Number, b: Number) -> float:
        """Return the product of two numbers."""
        return float(a * b)

    def divide(self, a: Number, b: Number) -> float:
        """Return the quotient of two numbers (a / b).

        Raises:
            CalculationError: If the divisor is zero.
        """
        if b == 0:
            raise CalculationError("Cannot divide by zero. Please enter a non-zero second number.")
        return float(a / b)

    def calculate(self, a: Number, b: Number, operation: str) -> float:
        """Perform the requested operation and return the result.

        Args:
            a: The first number.
            b: The second number.
            operation: One of the supported operation names from `Operation`.

        Returns:
            The calculation result as a float.

        Raises:
            CalculationError: If the operation is unsupported or the calculation fails.
        """
        operations = {
            Operation.ADD: self.add,
            Operation.SUBTRACT: self.subtract,
            Operation.MULTIPLY: self.multiply,
            Operation.DIVIDE: self.divide,
        }

        if operation not in operations:
            raise CalculationError(
                f"Unsupported operation '{operation}'. Please select a valid operation."
            )

        return operations[operation](a, b)
