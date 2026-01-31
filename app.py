from flask import Flask, request, jsonify
import os
from flask import render_template
from resume_parser import extract_text_from_pdf
from skill_extractor import extract_skills
from career_model import recommend_role
from score_resume import calculate_role_based_score, get_strength_level
app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze_resume():
    # 1. Check file
    if "resume" not in request.files:
        return jsonify({"error": "No resume file uploaded"}), 400

    resume_file = request.files["resume"]
    role = request.form.get("role", "General")

    # 2. Save file
    file_path = os.path.join(UPLOAD_FOLDER, resume_file.filename)
    resume_file.save(file_path)

    # 3. Run AI pipeline
    text = extract_text_from_pdf(file_path)
    skills = extract_skills(text)

    

    score, matched_skills, missing = calculate_role_based_score(skills, role)
    strength = get_strength_level(score)


    roles = recommend_role(skills)

    # 4. Prepare response
    response = {
        "ats_score": score,
        "strength": strength,
        "detected_skills": skills,
        "missing_skills": missing[:10],
        "recommended_role": roles[0][0],
        "alternative_roles": [r[0] for r in roles[1:3]]
    }


    return render_template(
        "result.html",
        ats_score=score,
        strength=strength,
        detected_skills=skills,
        missing_skills=missing[:10],
        recommended_role=roles[0][0],
        alternative_roles=[r[0] for r in roles[1:3]]
)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

