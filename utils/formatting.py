# ============================================================
# utils/formatting.py — UI Formatting & Display Helpers
# ============================================================
# Functions for rendering styled output boxes, badges, etc.
# ============================================================

import streamlit as st


# ──────────────────────────────────────────────
# STEP 1: Colored output boxes
# ──────────────────────────────────────────────

def render_error_box(message: str):
    """Renders a red error notification box."""
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #2d0a0a, #1a0505);
            border: 1px solid #e74c3c;
            border-left: 4px solid #e74c3c;
            border-radius: 8px;
            padding: 16px 20px;
            margin: 12px 0;
            color: #ff6b6b;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.9rem;
        ">
        ❌ {message}
        </div>
        """,
        unsafe_allow_html=True
    )


def render_success_box(message: str):
    """Renders a green success notification box."""
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #0a2d0f, #051a09);
            border: 1px solid #27ae60;
            border-left: 4px solid #2ecc71;
            border-radius: 8px;
            padding: 16px 20px;
            margin: 12px 0;
            color: #2ecc71;
            font-size: 0.9rem;
        ">
        ✅ {message}
        </div>
        """,
        unsafe_allow_html=True
    )


def render_info_box(message: str):
    """Renders a blue informational box."""
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #0a1a2d, #050d1a);
            border: 1px solid #3498db;
            border-left: 4px solid #3498db;
            border-radius: 8px;
            padding: 16px 20px;
            margin: 12px 0;
            color: #5dade2;
            font-size: 0.9rem;
        ">
        ℹ️ {message}
        </div>
        """,
        unsafe_allow_html=True
    )


# ──────────────────────────────────────────────
# STEP 2: Model badge renderer
# ──────────────────────────────────────────────

def render_model_badge(model_name: str):
    """Renders a small badge showing which AI model was used."""
    from utils.helpers import MODEL_INFO
    info = MODEL_INFO.get(model_name, {"label": model_name, "color": "#888", "use_case": ""})

    st.markdown(
        f"""
        <div style="
            display: inline-block;
            background: {info['color']}22;
            border: 1px solid {info['color']}66;
            border-radius: 20px;
            padding: 4px 14px;
            font-size: 0.78rem;
            color: {info['color']};
            margin: 8px 0 16px 0;
        ">
        🤖 Model: <strong>{info['label']}</strong> · {info.get('use_case', '')}
        </div>
        """,
        unsafe_allow_html=True
    )


# ──────────────────────────────────────────────
# STEP 3: Section header with icon
# ──────────────────────────────────────────────

def render_section_header(icon: str, title: str, subtitle: str = ""):
    """Renders a styled section header."""
    st.markdown(
        f"""
        <div style="margin: 8px 0 24px 0;">
            <h2 style="
                color: #e8e8e8;
                font-size: 1.6rem;
                font-weight: 700;
                margin-bottom: 4px;
            ">{icon} {title}</h2>
            {f'<p style="color: #888; font-size: 0.95rem; margin: 0;">{subtitle}</p>' if subtitle else ''}
        </div>
        """,
        unsafe_allow_html=True
    )


# ──────────────────────────────────────────────
# STEP 4: History card renderer
# ──────────────────────────────────────────────

def render_history_card(entry: dict):
    """Renders a single history entry card."""
    FEATURE_COLORS = {
        "Fix Error": "#e74c3c",
        "Improve Code": "#f39c12",
        "Generate Code": "#3498db",
        "Explain Code": "#27ae60",
    }
    color = FEATURE_COLORS.get(entry.get("feature", ""), "#888")

    st.markdown(
        f"""
        <div style="
            background: #141414;
            border: 1px solid #2a2a2a;
            border-left: 3px solid {color};
            border-radius: 6px;
            padding: 10px 14px;
            margin: 6px 0;
            font-size: 0.82rem;
        ">
            <span style="color: {color}; font-weight: 600;">{entry.get('feature', '')}</span>
            <span style="color: #555; float: right;">{entry.get('time', '')}</span>
            <br>
            <span style="color: #aaa;">{entry.get('input', '')}</span>
        </div>
        """,
        unsafe_allow_html=True
    )