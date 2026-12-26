
import streamlit as st
import json
from groq import Groq


MODEL = "openai/gpt-oss-20b"


def get_client():
    api_key = st.secrets["GROQ_API_KEY"].strip()
    return Groq(api_key=api_key)


def ask_ai(prompt):
    client = get_client()

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are CareerPath AI, a helpful career guidance "
                    "assistant. Give practical, clear and honest advice."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_completion_tokens=2500
    )

    return response.choices[0].message.content


def test_ai():
    return ask_ai(
        "Say: Hello! CareerPath AI is connected successfully."
    )


def analyze_resume(resume_text, selected_role):
    prompt = f"""
Analyze the following resume for the selected career role.

Selected role: {selected_role}

Resume:
{resume_text}

Provide a structured report with these sections:

1. Professional Summary
2. Skills Identified
3. Education
4. Projects and Experience
5. Strengths
6. Missing or Weak Skills for the selected role
7. Practical Suggestions for Improvement
8. Recommended Learning Roadmap
9. Overall Career Readiness

Be specific and supportive.
Do not invent qualifications or experience.
Mention when information is missing.
Do not treat your assessment as a hiring prediction.
"""

    return ask_ai(prompt)


def career_chat(question, resume_text="", selected_role="General"):
    prompt = f"""
You are CareerPath AI.

The user's selected career role is: {selected_role}

Resume context:
{resume_text[:10000]}

User question:
{question}

Give a helpful, beginner-friendly answer.
Use examples and actionable steps when useful.
"""

    return ask_ai(prompt)
