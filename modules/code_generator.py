# ============================================================
# code_generator.py — Code Generation Module
# ============================================================
# This module handles the "Generate Code" feature.
# Flow: User enters prompt → AI asks clarifications → AI generates code
# Model used: mixtral-8x7b-32768 (large context, great for generation)
# ============================================================

from modules.groq_client import call_code_generator
from modules.prompt_engineering import (
    CODE_GEN_CLARIFY_SYSTEM_PROMPT,
    CODE_GEN_SYSTEM_PROMPT,
    get_code_gen_clarify_user_prompt,
    get_code_gen_user_prompt
)


def get_clarification_questions(user_request: str) -> dict:
    """
    Given a user's code request, returns clarifying questions to ask before generating.

    Args:
        user_request (str): The user's description of what they want to build.

    Returns:
        dict: Contains 'success' (bool), 'response' (str), 'model_used' (str).
    """

    # STEP 1: Validate input
    if not user_request.strip():
        return {
            "success": False,
            "response": "Please describe what you'd like me to build.",
            "model_used": "N/A"
        }

    # STEP 2: Build prompt and call the API
    user_prompt = get_code_gen_clarify_user_prompt(user_request)

    response = call_code_generator(
        system_prompt=CODE_GEN_CLARIFY_SYSTEM_PROMPT,
        user_message=user_prompt
    )

    # STEP 3: Return structured result
    if response.startswith("❌ API Error"):
        return {
            "success": False,
            "response": response,
            "model_used": "mixtral-8x7b-32768"
        }

    return {
        "success": True,
        "response": response,
        "model_used": "mixtral-8x7b-32768"
    }


def generate_python_code(user_request: str, clarifications: str) -> dict:
    """
    Generates complete Python code based on user request + clarification answers.

    Args:
        user_request (str): Original user request/description.
        clarifications (str): User's answers to the clarification questions.

    Returns:
        dict: Contains 'success' (bool), 'response' (str), 'model_used' (str).
    """

    # STEP 1: Validate inputs
    if not user_request.strip():
        return {
            "success": False,
            "response": "Request is missing. Please describe what you want to build.",
            "model_used": "N/A"
        }

    # STEP 2: If no clarifications given, use a default message
    clarifications_text = clarifications.strip() if clarifications.strip() else \
        "No additional details provided — use reasonable defaults."

    # STEP 3: Build prompt and call the API
    user_prompt = get_code_gen_user_prompt(user_request, clarifications_text)

    response = call_code_generator(
        system_prompt=CODE_GEN_SYSTEM_PROMPT,
        user_message=user_prompt
    )

    # STEP 4: Return structured result
    if response.startswith("❌ API Error"):
        return {
            "success": False,
            "response": response,
            "model_used": "mixtral-8x7b-32768"
        }

    return {
        "success": True,
        "response": response,
        "model_used": "mixtral-8x7b-32768"
    }


# ──────────────────────────────────────────────
# Sample prompts for the UI demo button
# ──────────────────────────────────────────────

SAMPLE_PROMPTS = [
    "Build a web scraper that extracts product names and prices from an e-commerce page",
    "Create a CSV file parser that reads student grades and calculates statistics",
    "Write a REST API client that fetches weather data and saves it to a JSON file",
    "Build a simple to-do list manager with add, remove, and list functions",
    "Create a password generator with customizable length and character types",
]