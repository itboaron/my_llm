# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


import ollama
import role_promet

import ollama
import parser_utils
import role_promet


def identify_pattern(user_code):
    """
    Step 1: Act as a classifier to find the right pattern.
    """
    patterns_list = ", ".join(role_promet.PATTERN_LIBRARY.keys())

    detection_prompt = f"""
    Analyze this Java code and determine if it matches one of these patterns: {patterns_list}.
    If it matches, return ONLY the name of the pattern. 
    If it doesn't match any, return 'None'.

    CODE:
    {user_code}
    """

    response = ollama.chat(
        model='deepseek-coder:6.7b',
        messages=[{'role': 'user', 'content': detection_prompt}]
    )
    return response['message']['content'].strip()


def refactor_pipeline(user_code,temperature=0.1, top_p=0.9):
    # 1. Detect the pattern
    print("Step 1: Identifying Code Smell...")
    detected = identify_pattern(user_code)

    if detected == "None" or detected not in role_promet.PATTERN_LIBRARY:
        return {
            "refactored_code": user_code,
            "explanation": f"No specific design pattern match found (AI suggested: {detected})."
        }

    # 2. Refactor using the specific Few-Shot prompt
    print(f"Step 2: Refactoring using {detected} Pattern...")
    raw_output = refactor_with_ollama(user_code, detected, temperature, top_p)
    clean_code, rationale = parser_utils.extract_code_and_explanation(raw_output)

    return {
        "refactored_code": clean_code,
        "explanation": rationale,
        "pattern_used": detected
    }


def refactor_with_ollama(user_code, pattern_choice,temperature=0.1, top_p=0.9):
    full_prompt = role_promet.generate_prompt(user_code, pattern_choice)

    response = ollama.chat(
        model='deepseek-coder:6.7b',
        messages=[
            {
                'role': 'system',
                'content': 'You are a Java Refactoring engine. You only output valid code.'
            },
            {
                'role': 'user',
                'content': full_prompt
            }
        ],
        options={
            'temperature': temperature,
            'top_p': top_p,
            'num_ctx': 4096  # Ensure enough room for your examples
        }
    )

    return response['message']['content']


# Usage
if __name__ == "__main__":
    # הקוד כאן ירוץ רק כשמריצים את main.py ישירות
    test_code = "public void test() { if(x==1) doA(); }"
    test_pattern = "Strategy"

    # עכשיו הקריאה נכונה עם 2 ארגומנטים
    print(refactor_with_ollama(test_code, test_pattern))