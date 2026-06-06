from openai import OpenAI

# הגדרת הלקוח - כאן בחרתי ב-DeepSeek כדוגמה בגלל ההתאמה שלו לקוד.
# אם תרצה לעבור ל-OpenAI (ChatGPT), פשוט תמחק את שורת ה-base_url ותחליף את המפתח.
client = OpenAI(
    api_key="sk-373d7d2efd0f47cc836c6fd52c697cc6",
    base_url="https://api.deepseek.com"
)


def analyze_and_refactor_code(full_prompt: str, temperature: float, top_p: float) -> str:
    """
    מקבלת את הפרומפט המלא והסגור שג'ונרט, ושולחת אותו כ-Task למודל
    """
    try:
        messages = [
            {"role": "user", "content": full_prompt}
        ]

        response = client.chat.completions.create(
            model="deepseek-coder",
            messages=messages,
            temperature=temperature,
            top_p=top_p,
            max_tokens=2000
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error connecting to LLM API: {str(e)}"