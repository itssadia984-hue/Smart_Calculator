"""Smart Calculator - Streamlit application entry point."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from calculator.operations import Calculator, CalculationError, Operation
from components.calculator_ui import render_calculator_inputs, render_result_card
from components.header import render_header
from components.history import render_history
from utils.formatters import build_history_entry
from utils.validators import ValidationError, validate_inputs


APP_TITLE = "Smart Calculator"
APP_ICON = "🧮"
BASE_DIR = Path(__file__).resolve().parent
CSS_PATH = BASE_DIR / "assets" / "style.css"
HISTORY_LIMIT = 20


def configure_page() -> None:
    """Configure Streamlit page settings."""
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon=APP_ICON,
        layout="wide",
        initial_sidebar_state="collapsed",
    )


def load_css(css_path: Path) -> None:
    """Load and inject local CSS into the Streamlit app."""
    if not css_path.exists():
        st.warning("Custom style file was not found. The app will use default styling.")
        return

    try:
        css = css_path.read_text(encoding="utf-8")
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    except OSError:
        st.warning("Could not load custom styles. The app will use default styling.")


def initialize_session_state() -> None:
    """Initialize required session state keys."""
    defaults = {
        "num1": 0.0,
        "num2": 0.0,
        "selected_operation": Operation.ADD,
        "history": [],
        "last_result": None,
        "last_error": None,
        "show_success": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def clear_inputs() -> None:
    """Reset calculator inputs and messages."""
    st.session_state.num1 = 0.0
    st.session_state.num2 = 0.0
    st.session_state.selected_operation = Operation.ADD
    st.session_state.last_error = None
    st.session_state.show_success = False
    # Keep last_result visible so users can still see the previous answer.


def clear_history() -> None:
    """Clear calculation history."""
    st.session_state.history = []
    st.session_state.show_success = False
    st.session_state.last_error = None


def handle_calculation(
    num1_raw: float,
    num2_raw: float,
    operation: str,
    calculator: Calculator,
) -> None:
    """Validate input, perform calculation, and update session state."""
    try:
        validated = validate_inputs(num1_raw, num2_raw, operation)
        result = calculator.calculate(
            validated["num1"],
            validated["num2"],
            validated["operation"],
        )

        entry = build_history_entry(
            validated["num1"],
            validated["num2"],
            validated["operation"],
            result,
        )

        st.session_state.last_result = entry
        st.session_state.last_error = None
        st.session_state.show_success = True
        st.session_state.history = [entry, *st.session_state.history][:HISTORY_LIMIT]

    except ValidationError as exc:
        st.session_state.last_error = str(exc)
        st.session_state.show_success = False
    except CalculationError as exc:
        st.session_state.last_error = str(exc)
        st.session_state.show_success = False
    except Exception:
        # Catch-all to avoid exposing raw tracebacks to end users.
        st.session_state.last_error = "Something went wrong while calculating. Please try again."
        st.session_state.show_success = False


def render_app() -> None:
    """Render the full Smart Calculator application."""
    configure_page()
    load_css(CSS_PATH)
    initialize_session_state()

    calculator = Calculator()

    render_header()

    left_col, right_col = st.columns([1.35, 1], gap="large")

    with left_col:
        with st.container(border=True):
            num1, num2, operation, calculate_clicked = render_calculator_inputs(on_clear=clear_inputs)

            if calculate_clicked:
                handle_calculation(num1, num2, operation, calculator)

    with right_col:
        with st.container(border=True):
            render_result_card(st.session_state.last_result, st.session_state.last_error)

    st.markdown("<div style='height: 0.75rem;'></div>", unsafe_allow_html=True)

    with st.container(border=True):
        clear_history_clicked = render_history(st.session_state.history)
        if clear_history_clicked:
            clear_history()
            st.rerun()


def main() -> None:
    """Application entry point."""
    render_app()


if __name__ == "__main__":
    main()
