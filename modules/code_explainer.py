# ============================================================
# code_explainer.py — Code Explanation Module
# ============================================================
# This module handles the "Explain Code" feature.
# It takes any Python code and explains it in beginner-friendly terms.
# Model used: gemma2-9b-it (concise, great at teaching explanations)
# ============================================================

from modules.groq_client import call_explainer_improver
from modules.prompt_engineering import (
    CODE_EXPLAIN_SYSTEM_PROMPT,
    get_code_explain_user_prompt
)


def explain_python_code(code: str) -> dict:
    """
    Takes Python code and returns a detailed, beginner-friendly explanation.

    Args:
        code (str): The Python code to explain.

    Returns:
        dict: Contains 'success' (bool), 'response' (str), 'model_used' (str).
    """

    # STEP 1: Validate input
    if not code.strip():
        return {
            "success": False,
            "response": "Please paste the Python code you'd like explained.",
            "model_used": "N/A"
        }

    # STEP 2: Build prompt and call the API
    user_prompt = get_code_explain_user_prompt(code)

    response = call_explainer_improver(
        system_prompt=CODE_EXPLAIN_SYSTEM_PROMPT,
        user_message=user_prompt
    )

    # STEP 3: Return structured result
    if response.startswith("❌ API Error"):
        return {
            "success": False,
            "response": response,
            "model_used": "gemma2-9b-it"
        }

    return {
        "success": True,
        "response": response,
        "model_used": "gemma2-9b-it"
    }


# ──────────────────────────────────────────────
# Sample code for the UI demo button
# ──────────────────────────────────────────────

SAMPLE_CODE_TO_EXPLAIN = '''from functools import reduce
from typing import List, Optional

def find_top_students(
    grades: dict[str, List[int]],
    threshold: float = 80.0,
    top_n: Optional[int] = None
) -> list[tuple[str, float]]:
    """Find students who scored above threshold, sorted by average."""
    averages = {
        name: reduce(lambda acc, x: acc + x, scores) / len(scores)
        for name, scores in grades.items()
        if scores
    }

    top_students = sorted(
        [(name, avg) for name, avg in averages.items() if avg >= threshold],
        key=lambda x: x[1],
        reverse=True
    )

    return top_students[:top_n] if top_n else top_students

# Example usage
student_grades = {
    "Alice": [92, 88, 95, 91],
    "Bob": [75, 68, 72, 70],
    "Carol": [85, 90, 88, 92],
    "Dave": [60, 55, 65, 58],
}

top = find_top_students(student_grades, threshold=80.0, top_n=2)
for name, avg in top:
    print(f"{name}: {avg:.1f}")
'''