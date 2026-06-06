import re


def extract_code_and_explanation(raw_response):
    # Regex למציאת הבלוק של הקוד
    # re.DOTALL מאפשר לנקודה (.) לתפוס גם ירידות שורה
    code_pattern = r"```java\s*(.*?)\s*```"
    match = re.search(code_pattern, raw_response, re.DOTALL)

    if match:
        extracted_code = match.group(1).strip()
        # כל מה שמופיע אחרי סגירת הקוד נחשב להסבר
        explanation = raw_response.split("```")[-1].strip()
        return extracted_code, explanation
    else:
        # במקרה שהמודל לא השתמש בגרשיים, נחזיר את הכל כקוד (או נחפש לוגיקה חלופית)
        return raw_response, "No separate explanation found."


def professional_parser(raw_text):
    # חילוץ קוד כפי שעשינו קודם
    code_pattern = r"```java\s*(.*?)\s*```"
    code_match = re.search(code_pattern, raw_text, re.DOTALL)
    code = code_match.group(1).strip() if code_match else raw_text

    # חיפוש מילת המפתח "Rationale:"
    if "Rationale:" in raw_text:
        explanation = raw_text.split("Rationale:")[-1].strip()
    else:
        explanation = "Refactoring performed based on detected code smell."

    return {"code": code, "explanation": explanation}