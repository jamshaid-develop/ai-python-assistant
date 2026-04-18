# ============================================================
# code_improver.py — Code Improvement Module
# ============================================================
# This module handles the "Improve Code" feature.
# It takes working code and returns an optimized, cleaner version.
# Model used: gemma2-9b-it (fast, great at refactoring + explanations)
# ============================================================

from modules.groq_client import call_explainer_improver
from modules.prompt_engineering import (
    CODE_IMPROVE_SYSTEM_PROMPT,
    get_code_improve_user_prompt
)


def improve_python_code(code: str) -> dict:
    """
    Takes Python code and returns an improved version with explanations.

    Args:
        code (str): The Python code to be improved.

    Returns:
        dict: Contains 'success' (bool), 'response' (str), 'model_used' (str).
    """

    # STEP 1: Validate input
    if not code.strip():
        return {
            "success": False,
            "response": "Please paste the Python code you'd like to improve.",
            "model_used": "N/A"
        }

    if len(code.strip()) < 20:
        return {
            "success": False,
            "response": "Code seems too short. Please paste a more complete snippet.",
            "model_used": "N/A"
        }

    # STEP 2: Build the user prompt
    user_prompt = get_code_improve_user_prompt(code)

    # STEP 3: Call the Groq API with the Explainer/Improver model
    response = call_explainer_improver(
        system_prompt=CODE_IMPROVE_SYSTEM_PROMPT,
        user_message=user_prompt
    )

    # STEP 4: Return structured result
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

SAMPLE_CODE_TO_IMPROVE = '''import json
import os

def read_file(filename):
    f = open(filename, 'r')
    data = f.read()
    f.close()
    return data

def process_users(file):
    content = read_file(file)
    data = json.loads(content)
    result = []
    for i in range(len(data)):
        user = data[i]
        if user['age'] >= 18:
            name = user['name']
            age = user['age']
            email = user['email']
            result.append({'name': name, 'age': age, 'email': email})
    return result

def save_results(results, output_file):
    f = open(output_file, 'w')
    f.write(json.dumps(results))
    f.close()

users = process_users('users.json')
save_results(users, 'adults.json')
print("Done! Found " + str(len(users)) + " adult users")
'''