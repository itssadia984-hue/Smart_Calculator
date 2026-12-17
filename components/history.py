"""History panel component."""

from __future__ import annotations

from typing import Any

import streamlit as st


def render_history(history_items: list[dict[str, Any]]) -> bool:
    """Render the calculation history and return True if clear was requested."""
    title_col, action_col = st.columns([4, 1.2], gap="small")
    with title_col:
        st.markdown('<div class="panel-title">Calculation History</div>', unsafe_allow_html=True)
        st.markdown(
            '<p class="panel-subtitle">Your recent calculations for this session.</p>',
            unsafe_allow_html=True,
        )
    with action_col:
        st.markdown('<div class="history-clear-wrap"></div>', unsafe_allow_html=True)
        clear_clicked = st.button(
            "Clear History",
            key="clear_history_btn",
            use_container_width=True,
            disabled=len(history_items) == 0,
        )

    if not history_items:
        st.markdown(
            """
            <div class="history-empty">
                <p class="history-empty-title">No calculations yet</p>
                <p class="history-empty-text">Complete a calculation and it will show up here.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        return clear_clicked

    st.markdown(f'<p class="history-count">{len(history_items)} saved calculation(s)</p>', unsafe_allow_html=True)
    st.markdown('<div class="history-list">', unsafe_allow_html=True)
    for item in history_items:
        st.markdown(
            f"""
            <div class="history-item">
                <div class="history-item-main">
                    <p class="history-expression">{item['expression']}</p>
                    <p class="history-meta">{item['operation_label']}</p>
                </div>
                <div class="history-item-side">
                    <span class="history-result">{item['result_display']}</span>
                    <span class="history-time">{item.get('timestamp', '')}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)

    return clear_clicked
