# ============================================================
# utils/helpers.py — Utility Helper Functions
# ============================================================
# General-purpose helper functions used across the app.
# ============================================================

import streamlit as st
from datetime import datetime


# ──────────────────────────────────────────────
# STEP 1: Query history management
# ──────────────────────────────────────────────

def add_to_history(feature: str, input_summary: str, response_preview: str):
    """
    Saves a query to the session-based history (last 3 queries).

    Args:
        feature (str): Which feature was used (e.g., "Fix Error").
        input_summary (str): Short preview of what was input.
        response_preview (str): First 100 chars of the AI response.
    """
    # Initialize history list if it doesn't exist yet
    if "query_history" not in st.session_state:
        st.session_state.query_history = []

    # Build a history entry with timestamp
    entry = {
        "feature": feature,
        "input": input_summary[:80] + "..." if len(input_summary) > 80 else input_summary,
        "preview": response_preview[:100] + "..." if len(response_preview) > 100 else response_preview,
        "time": datetime.now().strftime("%H:%M:%S")
    }

    # Add to front of list and keep only last 3
    st.session_state.query_history.insert(0, entry)
    st.session_state.query_history = st.session_state.query_history[:3]


def get_history() -> list:
    """Returns the current query history list."""
    return st.session_state.get("query_history", [])


# ──────────────────────────────────────────────
# STEP 2: Session state helpers
# ──────────────────────────────────────────────

def init_session_state():
    """
    Initializes all required session state variables at app start.
    Call this once at the top of main.py.
    """
    defaults = {
        "query_history": [],
        "gen_stage": "prompt",          # 'prompt' | 'clarify' | 'generate'
        "gen_request": "",
        "gen_clarifications_text": "",
        "gen_questions_response": "",
    }
    for key, default_value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = default_value


# ──────────────────────────────────────────────
# STEP 3: Model info helper
# ──────────────────────────────────────────────

MODEL_INFO = {
    "llama-3.3-70b-versatile": {
        "label": "LLaMA 3.3 70B",
        "use_case": "Error Fixing",
        "reason": "Large accurate model — best for debugging complex Python errors",
        "color": "#e74c3c"
    },
    "llama-3.1-8b-instant": {
        "label": "LLaMA 3.1 8B Instant",
        "use_case": "Code Generation",
        "reason": "Fast with large context — great for generating complete code",
        "color": "#3498db"
    },
    "openai/gpt-oss-20b": {
        "label": "GPT-OSS 20B",
        "use_case": "Explain & Improve",
        "reason": "Efficient and precise — excellent for explanations and refactoring",
        "color": "#27ae60"
    },
}


def get_model_badge(model_name: str) -> str:
    """Returns a display string for the model used."""
    info = MODEL_INFO.get(model_name, {})
    if info:
        return f"{info['label']} · {info['use_case']}"
    return model_name