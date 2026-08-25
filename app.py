from flask import Flask, render_template, request
import PyPDF2
from resume_parser import extract_skills, calculate_score, get_suggestions, ai_resume_suggestions
from job_matcher import match_job
from chatbot import get_ai_feedback

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['resume']
    text = ""

    pdf = PyPDF2.PdfReader(file)
    for page in pdf.pages:
        if page.extract_text():
            text += page.extract_text()

    skills = extract_skills(text)
    resume_score = calculate_score(text, skills)
    suggestions = get_suggestions(text, skills)

    # 🔥 SAFE AI CALL
    try:
        ai_suggestions = ai_resume_suggestions(text)
    except:
        ai_suggestions = "⚠ AI suggestions unavailable (API quota exceeded)"

    job_roles = {
        "Data Scientist": "python machine learning data science statistics",
        "Web Developer": "html css javascript frontend backend",
        "Software Engineer": "java python algorithms problem solving",
        "Data Analyst": "sql excel power bi data visualization"
    }

    match_results = {}
    for role, desc in job_roles.items():
        match_results[role] = match_job(text, desc)

    best_role = max(match_results, key=match_results.get)

    return render_template(
        'result.html',
        skills=skills,
        resume_score=resume_score,
        match_results=match_results,
        best_role=best_role,
        suggestions=suggestions,
        ai_suggestions=ai_suggestions
    )

@app.route('/chat')
def chat():
    return render_template('chat.html', question="Tell me about yourself")

@app.route('/answer', methods=['POST'])
def answer():
    user_answer = request.form['answer']

    # 🔥 SAFE AI CALL
    try:
        feedback = get_ai_feedback(user_answer)
    except:
        feedback = "⚠ AI feedback unavailable (API quota exceeded)"

    return render_template(
        'chat.html',
        feedback=feedback,
        question="Next Question: What are your strengths?"
    )

if __name__ == '__main__':
    app.run(debug=True)