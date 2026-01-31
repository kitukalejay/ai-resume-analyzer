import pandas as pd
from resume_parser import extract_text_from_pdf

# Load skills database
skills_db = pd.read_csv("data/skills.csv")

def extract_skills(resume_text):
    found_skills = []
    resume_text = resume_text.lower()

    for skill in skills_db["skill"]:
        if skill in resume_text:
            found_skills.append(skill)

    return list(set(found_skills))  # remove duplicates


# Test the skill extractor
if __name__ == "__main__":
    resume_path = "sample_resume.pdf"
    text = extract_text_from_pdf(resume_path)
    skills = extract_skills(text)

    print("===== DETECTED SKILLS =====")
    for s in skills:
        print(s)
