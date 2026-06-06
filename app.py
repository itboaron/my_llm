import streamlit as st
import re
from llm_service import analyze_and_refactor_code

# --- הזרקת הפונקציה הדינמית שלך ---
# תעלה לקובץ שבו נמצאת הפונקציה generate_prompt ששלחת לי (למשל role_prompt)
from role_promet import generate_prompt

# הגדרות דף רחב לתצוגת Side-by-Side
st.set_page_config(layout="wide", page_title="Java Refactoring Tool")

st.title(" AI Java Architect: Design Pattern Refactorer")
st.markdown("Upload your 'smelly' Java code and watch the AI apply Design Patterns.")

# תפריט בחירה לתבנית העיצוב - וודא שהשמות תואמים למפתחות ב-patterns.PATTERN_LIBRARY
pattern_choice = st.selectbox("Select Target Design Pattern", ["Strategy", "State", "Adapter", "Abstract_factory"])

st.header("ML Configuration")
temp = st.slider("Temperature", 0.0, 1.0, 0.1, help="Higher = More creative, Lower = More precise")
top_p = st.slider("Top-P (Nucleus Sampling)", 0.0, 1.0, 0.9)

st.divider()
st.info("Model: DeepSeek-Coder (API Cloud)")


def parse_llm_response(text):
    """
    מחפש את בלוק הקוד, ואת ה-Rationale שיופיע בסוף.
    """
    # 1. ניסיון לחלץ קוד מתוך בלוק מובנה של Markdown
    code_match = re.search(r"```java\s*(.*?)\s*```", text, re.DOTALL)

    if code_match:
        extracted_code = code_match.group(1)
        explanation = text.replace(code_match.group(0), "").strip()
    else:
        # 2. פתרון גיבוי: אם המודל לא שם סוגרי קוד, נחתוך לפי מילת המפתח Rationale:
        if "Rationale:" in text:
            parts = text.split("Rationale:", 1)
            extracted_code = parts[0].strip()
            explanation = "Rationale: " + parts[1].strip()
        else:
            extracted_code = text
            explanation = "Refactoring completed successfully."

    return {
        "refactored_code": extracted_code,
        "explanation": explanation
    }


# העלאת קובץ
uploaded_file = st.file_uploader("Choose a Java file", type="java")

if uploaded_file is not None:
    user_code = uploaded_file.read().decode("utf-8")

    col1, col2 = st.columns(2)
    st.write(f"Estimated Prompt Tokens: {len(user_code) // 4}")

    with col1:
        st.subheader("Original Code (Smelly)")
        st.code(user_code, language="java")

    if st.button("Refactor Code "):
        with st.spinner("Generating prompt and calling LLM..."):
            # 1. קריאה לפונקציה שלך שמייצרת את הבלוק המלא
            full_prompt_string = generate_prompt(user_code=user_code, pattern_name=pattern_choice.lower())

            # 2. שליחת הפרומפט המובנה לשרת ה-API
            raw_api_response = analyze_and_refactor_code(
                full_prompt=full_prompt_string,
                temperature=temp,
                top_p=top_p
            )

            # 3. פירוק התוצאה להצגה במסכים
            result = parse_llm_response(raw_api_response)

            with col2:
                st.subheader("Refactored Code (Clean)")
                st.code(result["refactored_code"], language="java")

                st.info(f"**Analysis Details:**\n\n{result['explanation']}")

                # כפתור הורדה
                st.download_button(
                    label="Download Refactored Code",
                    data=result["refactored_code"],
                    file_name=f"Refactored_{pattern_choice}.java",
                    mime="text/x-java"
                )