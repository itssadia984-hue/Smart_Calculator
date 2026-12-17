"""Calculator UI components."""

from __future__ import annotations

from typing import Any

import streamlit as st

from calculator.operations import Operation
from utils.formatters import format_number


OPERATION_META = {
    Operation.ADD: {"symbol": "+", "label": "Add", "hint": "Sum two numbers"},
    Operation.SUBTRACT: {"symbol": "-", "label": "Subtract", "hint": "Find the difference"},
    Operation.MULTIPLY: {"symbol": "×", "label": "Multiply", "hint": "Get the product"},
    Operation.DIVIDE: {"symbol": "÷", "label": "Divide", "hint": "Get the quotient"},
}


def _ensure_ui_state() -> None:
    """Ensure UI-related session state keys exist."""
    defaults = {
        "num1": 0.0,
        "num2": 0.0,
        "selected_operation": Operation.ADD,
        "last_result": None,
        "last_error": None,
        "show_success": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def _set_operation(operation: str) -> None:
    """Update the selected operation in session state."""
    st.session_state.selected_operation = operation


def render_operation_selector() -> str:
    """Render operation selection buttons and return the selected operation."""
    st.markdown('<p class="section-label">Choose Operation</p>', unsafe_allow_html=True)
    cols = st.columns(4, gap="small")

    for col, operation in zip(cols, Operation.all()):
        meta = OPERATION_META[operation]
        is_selected = st.session_state.get("selected_operation") == operation
        button_label = f"{meta['symbol']}  {meta['label']}"
        with col:
            st.button(
                button_label,
                key=f"op_{operation.lower()}",
                use_container_width=True,
                type="primary" if is_selected else "secondary",
                on_click=_set_operation,
                args=(operation,),
                help=meta["hint"],
            )

    return st.session_state.get("selected_operation", Operation.ADD)


def render_calculator_inputs(on_clear=None) -> tuple[float, float, str, bool]:
    """Render the calculator inputs and action buttons.

    Args:
        on_clear: Optional callback invoked when the Clear Inputs button is clicked.

    Returns:
        A tuple of (num1, num2, selected_operation, calculate_clicked).
    """
    _ensure_ui_state()

    st.markdown('<div class="panel-title">Calculator</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="panel-subtitle">Enter two numbers, choose an operation, and get instant results.</p>',
        unsafe_allow_html=True,
    )

    input_col1, input_col2 = st.columns(2, gap="medium")
    with input_col1:
        num1 = st.number_input(
            "First Number",
            key="num1",
            format="%.10f",
            step=1.0,
            help="Enter the first number (integers or decimals).",
        )
    with input_col2:
        num2 = st.number_input(
            "Second Number",
            key="num2",
            format="%.10f",
            step=1.0,
            help="Enter the second number (integers or decimals).",
        )

    selected_operation = render_operation_selector()

    st.markdown('<div class="action-spacer"></div>', unsafe_allow_html=True)
    action_col1, action_col2 = st.columns([2, 1], gap="small")
    with action_col1:
        calculate_clicked = st.button(
            "Calculate Result",
            key="calculate_btn",
            type="primary",
            use_container_width=True,
        )
    with action_col2:
        st.button(
            "Clear Inputs",
            key="clear_inputs_btn",
            use_container_width=True,
            on_click=on_clear,
        )

    return float(num1), float(num2), selected_operation, calculate_clicked


def render_result_card(result_state: dict[str, Any] | None, error_message: str | None) -> None:
    """Render the result display card."""
    st.markdown('<div class="panel-title">Result</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="panel-subtitle">Your calculation output appears here.</p>',
        unsafe_allow_html=True,
    )

    if error_message:
        st.markdown(
            f"""
            <div class="result-card result-card-error">
                <p class="result-label">Calculation Error</p>
                <div class="result-value result-value-error">Oops!</div>
                <p class="result-expression">{error_message}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.error(error_message)
        return

    if not result_state:
        st.markdown(
            """
            <div class="result-card result-card-idle">
                <p class="result-label">Ready when you are</p>
                <div class="result-value">0</div>
                <p class="result-expression">Enter numbers and click <strong>Calculate Result</strong>.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.info("No calculation yet. Your result will appear here.")
        return

    st.markdown(
        f"""
        <div class="result-card result-card-success">
            <p class="result-label">{result_state['operation_label']}</p>
            <div class="result-value">{result_state['result_display']}</div>
            <p class="result-expression">{result_state['expression']}</p>
            <div class="result-meta">
                <span><strong>First:</strong> {result_state['num1_display']}</span>
                <span><strong>Second:</strong> {result_state['num2_display']}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.success("Calculation completed successfully.")
