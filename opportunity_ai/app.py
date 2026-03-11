import os
from datetime import datetime
from flask import Flask, render_template, request, jsonify, url_for

app = Flask(__name__, template_folder="templates", static_folder="static")


# ---------------------------------------------------------------------
# Sample opportunity catalog (can be replaced by real API/DB later)
# ---------------------------------------------------------------------
OPPORTUNITIES = [
    {
        "title": "Global Youth Scholarship",
        "organization": "UN Foundation",
        "location": "Global",
        "category": "scholarship",
        "deadline": "2025-12-01",
        "skills": ["leadership", "community", "sustainability"],
        "interests": ["policy", "development"],
        "education_level": "undergraduate",
        "link": "https://example.org/scholarship",
        "description": "Funding for youth leaders driving community impact."
    },
    {
        "title": "AI Research Internship",
        "organization": "OpenAI Fellows",
        "location": "Remote",
        "category": "internship",
        "deadline": "2025-06-15",
        "skills": ["python", "machine learning", "deep learning"],
        "interests": ["ai", "research"],
        "education_level": "undergraduate",
        "link": "https://example.org/ai-intern",
        "description": "Remote internship on applied ML projects."
    },
    {
        "title": "Europe Civic Tech Fellowship",
        "organization": "EU Digital Lab",
        "location": "Europe",
        "category": "fellowship",
        "deadline": "2025-09-01",
        "skills": ["product", "design", "data"],
        "interests": ["civic tech", "open data"],
        "education_level": "graduate",
        "link": "https://example.org/civic-fellow",
        "description": "Paid fellowship building civic technology products."
    },
    {
        "title": "Global Hackathon Series",
        "organization": "DevPost",
        "location": "Remote",
        "category": "hackathon",
        "deadline": "2025-05-20",
        "skills": ["python", "javascript", "design"],
        "interests": ["startups", "hackathons"],
        "education_level": "any",
        "link": "https://example.org/hack",
        "description": "Win prizes by shipping in 48 hours."
    },
    {
        "title": "Women in STEM Grant",
        "organization": "TechForward",
        "location": "Global",
        "category": "grant",
        "deadline": "2025-07-10",
        "skills": ["research", "engineering"],
        "interests": ["stem", "equity"],
        "education_level": "any",
        "link": "https://example.org/stem-grant",
        "description": "Micro-grants for women pursuing STEM innovations."
    },
]


def score_opportunity(opp, profile):
    score = 0
    skills = profile.get("skills", [])
    interests = profile.get("interests", [])
    country = profile.get("country", "").lower()
    level = profile.get("education_level", "").lower()

    for s in skills:
        if s in opp["skills"]:
            score += 2
    for i in interests:
        if i in opp["interests"]:
            score += 2

    if country and (country in opp["location"].lower() or opp["location"].lower() in ["remote", "global"]):
        score += 1
    if opp["education_level"] in ["any", level]:
        score += 1
    return score


# ---------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------
@app.route("/")
def home():
    return render_template("home.html")


@app.route("/profile")
def profile():
    return render_template("profile.html")


@app.route("/recommend", methods=["POST"])
def recommend():
    age = request.form.get("age", "").strip()
    country = request.form.get("country", "").strip()
    education_level = request.form.get("education_level", "").strip().lower()
    skills = [s.strip().lower() for s in request.form.get("skills", "").split(",") if s.strip()]
    interests = [i.strip().lower() for i in request.form.get("interests", "").split(",") if i.strip()]

    profile_data = {
        "age": age,
        "country": country,
        "education_level": education_level,
        "skills": skills,
        "interests": interests,
    }

    scored = []
    for opp in OPPORTUNITIES:
        s = score_opportunity(opp, profile_data)
        scored.append((s, opp))
    scored.sort(key=lambda x: x[0], reverse=True)
    top = [o for s, o in scored if s > 0][:5] or [o for _, o in scored[:5]]

    return render_template("recommend.html", opportunities=top, profile=profile_data)


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    msg = (data.get("message") or "").lower()
    reply = "Tell me your skills, interests, and country so I can suggest opportunities."
    if "scholar" in msg:
        reply = "Look at the Global Youth Scholarship and Women in STEM Grant."
    elif "intern" in msg:
        reply = "Try the AI Research Internship; it's remote and ML-focused."
    elif "hackathon" in msg or "competition" in msg:
        reply = "Join the Global Hackathon Series to build fast and win prizes."
    elif "grant" in msg:
        reply = "Consider the Women in STEM Grant for funding your idea."
    return jsonify({"reply": reply})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5001))
    app.run(host="0.0.0.0", port=port, debug=True)
