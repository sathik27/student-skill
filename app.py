import os
import urllib.parse

from flask import Flask, jsonify, render_template, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

SKILLS = {
    "computers": ["Python Coding", "Web Development", "Data Analysis"],
    "design": ["UI Design", "Video Editing", "Graphic Design"],
    "business": ["Digital Marketing", "Excel", "Copywriting"],
    "language": ["Spoken English", "Public Speaking", "Content Writing"],
    "numbers": ["Excel", "Data Analysis", "Accounting Basics"],
    "helping": ["Teaching", "Spoken English", "Digital Marketing"],
}


def free_resources(skill):
    q = urllib.parse.quote_plus(skill + " beginner free course")
    return [
        {"name": "YouTube (free videos)", "url": f"https://www.youtube.com/results?search_query={q}"},
        {"name": "freeCodeCamp", "url": f"https://www.freecodecamp.org/news/search/?query={q}"},
        {"name": "Coursera (free/audit options)", "url": f"https://www.coursera.org/search?query={q}"},
        {"name": "edX (free/audit options)", "url": f"https://www.edx.org/search?q={q}"},
        {"name": "Khan Academy", "url": f"https://www.khanacademy.org/search?page_search_query={q}"},
    ]


def learning_path(skill):
    return [
        f"Understand what {skill} is, in simple words",
        f"Learn the basic words used in {skill}",
        "Watch one beginner video and take notes",
        "Do one tiny practice task",
        "Build a small project",
        "Show your project to a friend and take feedback",
        "Improve the project",
        "Take the quiz and earn your certificate",
    ]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "Student Skill Agent"})


@app.route("/api/skills", methods=["POST"])
def skills():
    data = request.get_json(silent=True) or {}
    interest = (data.get("interest") or "computers").lower()
    suggested = SKILLS.get(interest, SKILLS["computers"])
    return jsonify({"success": True, "skills": suggested})


@app.route("/api/path", methods=["POST"])
def path():
    data = request.get_json(silent=True) or {}
    skill = (data.get("skill") or "Python Coding").strip()
    return jsonify({
        "success": True,
        "skill": skill,
        "steps": learning_path(skill),
        "resources": free_resources(skill),
    })


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    question = (data.get("question") or "").strip()
    skill = (data.get("skill") or "your skill").strip()
    if not question:
        return jsonify({"success": False, "message": "Ask me a doubt first."}), 400
    # First version: simple, safe explanation without an AI key.
    # Later: call Gemini here using GEMINI_API_KEY from environment variables.
    answer = (
        f"Good doubt. Think of {skill} like learning to ride a bicycle: "
        "first understand the idea, then practise one small part daily. "
        f"For your question — \"{question}\" — start with one beginner video, "
        "write 3 lines in your own words, and do one tiny example today."
    )
    return jsonify({"success": True, "answer": answer})


@app.route("/api/payment/test", methods=["POST"])
def payment_test():
    # Test/demo only. Real Razorpay integration must create an Order on the
    # server and verify the payment signature with RAZORPAY_KEY_SECRET
    # from environment variables. Never hard-code secrets.
    return jsonify({
        "success": True,
        "mode": "test",
        "amount_inr": 99,
        "message": "Test payment successful. No real money moved.",
        "payment_id": "pay_test_demo",
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=True)
