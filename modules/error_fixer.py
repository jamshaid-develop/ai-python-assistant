# ============================================================
# error_fixer.py — Error Fixing Module
# ============================================================
# This module handles the "Fix Error" feature.
# It takes buggy code + error message and returns a diagnosis + fix.
# Model used: llama-3.1-70b-versatile (best for debugging logic)
# ============================================================

from modules.groq_client import call_error_fixer
from modules.prompt_engineering import (
    ERROR_FIX_SYSTEM_PROMPT,
    get_error_fix_user_prompt
)


def fix_python_error(code: str, error_message: str) -> dict:
    """
    Analyzes buggy Python code and an error message, then returns a fix.

    Args:
        code (str): The Python code that has a bug.
        error_message (str): The error/traceback message received.

    Returns:
        dict: Contains 'success' (bool), 'response' (str), and 'model_used' (str).
    """

    # STEP 1: Validate inputs — make sure we have something to work with
    if not code.strip():
        return {
            "success": False,
            "response": "Please paste your Python code.",
            "model_used": "N/A"
        }

    if not error_message.strip():
        return {
            "success": False,
            "response": "Please paste the error message you received.",
            "model_used": "N/A"
        }

    # STEP 2: Build the user prompt using our prompt engineering module
    user_prompt = get_error_fix_user_prompt(code, error_message)

    # STEP 3: Call the Groq API with the Error Fixing model
    response = call_error_fixer(
        system_prompt=ERROR_FIX_SYSTEM_PROMPT,
        user_message=user_prompt
    )

    # STEP 4: Check for API errors and return structured result
    if response.startswith("❌ API Error"):
        return {
            "success": False,
            "response": response,
            "model_used": "llama-3.1-70b-versatile"
        }

    return {
        "success": True,
        "response": response,
        "model_used": "llama-3.1-70b-versatile"
    }


# ──────────────────────────────────────────────
# Sample inputs for the UI demo button
# ──────────────────────────────────────────────

SAMPLE_BUGGY_CODE = '''def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    average = total / len(numbers)
    return average

scores = [85, 92, 78, 90, 88]
print(f"Average score: {calculate_average(scores)}")

# Testing with empty list
empty_scores = []
print(f"Average of empty: {calculate_average(empty_scores)}")
'''

SAMPLE_ERROR_MESSAGE = '''Traceback (most recent call last):
  File "scores.py", line 12, in <module>
    print(f"Average of empty: {calculate_average(empty_scores)}")
  File "scores.py", line 5, in calculate_average
    average = total / len(numbers)
ZeroDivisionError: division by zero
'''