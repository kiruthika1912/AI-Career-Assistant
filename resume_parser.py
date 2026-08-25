import os
from openai import OpenAI

client = OpenAI(api_key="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")

skills_list = ["python", "java", "machine learning", "data science", "sql", "html", "css"]

def extract_skills(text):
    found_skills = []
    text = text.lower()

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return found_skills


def calculate_score(text, skills):
    score = 0

    score += len(skills) * 10

    word_count = len(text.split())
    if word_count > 300:
        score += 30
    elif word_count > 150:
        score += 20
    else:
        score += 10

    keywords = ["project", "experience", "internship", "skills"]
    for word in keywords:
        if word in text.lower():
            score += 5

    return min(score, 100)


def get_suggestions(text, skills):
    suggestions = []

    if len(skills) < 3:
        suggestions.append("Add more technical skills")

    if "project" not in text.lower():
        suggestions.append("Include project details")

    if "experience" not in text.lower():
        suggestions.append("Add work experience")

    return suggestions


def ai_resume_suggestions(text):
    prompt = f"""
    Analyze this resume and give:
    - Strengths
    - Weaknesses
    - Improvements
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt + text}]
    )

    return response.choices[0].message.content