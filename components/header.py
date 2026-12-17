"""Header component for the Smart Calculator UI."""

from __future__ import annotations

import streamlit as st


def render_header() -> None:
    """Render the application header."""
    st.markdown(
        """
        <div class="app-header">
            <div class="header-badge">SC</div>
            <div class="header-text">
                <p class="eyebrow">Professional Web Calculator</p>
                <h1 class="app-title">Smart Calculator</h1>
                <p class="app-subtitle">Simple, Fast &amp; Intelligent Calculations.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
