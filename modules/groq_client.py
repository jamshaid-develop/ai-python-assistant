# ============================================================
# groq_client.py — Groq API Client (Central API Handler)
# ============================================================
# This module manages all communication with the Groq API.
# It defines which model is used for each task and why.
# ============================================================

import streamlit as st
from groq import Groq

# ──────────────────────────────────────────────
# STEP 1: Define which models to use and why
# ──────────────────────────────────────────────
# ✅ All 3 are active Production models right now
# Model 1: Used for ERROR FIXING
# Why: llama-3.3-70b-versatile is highly accurate and great at debugging logic
MODEL_ERROR_FIX = "llama-3.3-70b-versatile"      # Error Fixing

# Model 2: Used for CODE GENERATION
# Why: llama-3.1-8b-instant has a large context window — great for understanding long specs
MODEL_CODE_GEN = "llama-3.1-8b-instant"           # Code Generation

# Model 3: Used for EXPLANATION and IMPROVEMENT
# Why: openai/gpt-oss-20b is fast, concise, and great for explanations and refactoring
MODEL_EXPLAIN_IMPROVE = "openai/gpt-oss-20b"      # Explain & Improve

# ──────────────────────────────────────────────
# STEP 2: Initialize Groq client using st.secrets
# ──────────────────────────────────────────────

def get_groq_client() -> Groq:
    """
    Creates and returns a Groq client using the API key stored in st.secrets.
    Usage in secrets.toml:
        [secrets]
        GROQ_API_KEY = "your_key_here"
    """
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except KeyError:
        st.error("⚠️ GROQ_API_KEY not found in st.secrets. Please add it to .streamlit/secrets.toml")
        st.stop()

    return Groq(api_key=api_key)


# ──────────────────────────────────────────────
# STEP 3: Core API call function (reusable)
# ──────────────────────────────────────────────

def call_groq(
    system_prompt: str,
    user_message: str,
    model: str,
    temperature: float = 0.3,
    max_tokens: int = 4096
) -> str:
    """
    Makes a chat completion call to the Groq API.

    Args:
        system_prompt (str): The role/context instructions for the AI.
        user_message (str): The actual user input/query.
        model (str): Groq model identifier string.
        temperature (float): Creativity level (0 = deterministic, 1 = creative).
        max_tokens (int): Max response length in tokens.

    Returns:
        str: The AI's response text, or an error message.
    """
    # STEP 3a: Get a fresh Groq client
    client = get_groq_client()

    try:
        # STEP 3b: Make the API call with structured messages
        response = client.chat.completions.create(
            model=model,
            messages=[
                  {"role": "system", "content": system_prompt},
                  {"role": "user",   "content": user_message}
            ],
            temperature=temperature,
            max_tokens=max_tokens,
        )

        # STEP 3c: Extract and return the response text
        return response.choices[0].message.content

    except Exception as e:
        # STEP 3d: Return a friendly error string on failure
        return f"❌ API Error: {str(e)}"


# ──────────────────────────────────────────────
# STEP 4: Convenience wrappers per feature
# ──────────────────────────────────────────────

def call_error_fixer(system_prompt: str, user_message: str) -> str:
    """Calls Groq using the Error-Fixing model."""
    return call_groq(system_prompt, user_message, MODEL_ERROR_FIX, temperature=0.2)


def call_code_generator(system_prompt: str, user_message: str) -> str:
    """Calls Groq using the Code-Generation model."""
    return call_groq(system_prompt, user_message, MODEL_CODE_GEN, temperature=0.4)


def call_explainer_improver(system_prompt: str, user_message: str) -> str:
    """Calls Groq using the Explanation/Improvement model."""
    return call_groq(system_prompt, user_message, MODEL_EXPLAIN_IMPROVE, temperature=0.3)