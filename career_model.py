import pandas as pd
from resume_parser import extract_text_from_pdf
from skill_extractor import extract_skills

# Load role-skill dataset
roles_df = pd.read_csv("data/roles_skills.csv")

def recommend_role(found_skills):
    role_scores = {}

    for _, row in roles_df.iterrows():
        role = row["role"]
        role_skills = row["skills"].split()

        match_count = 0
        for skill in found_skills:
            if skill in role_skills:
                match_count += 1

        role_scores[role] = match_count

    # Sort roles by highest match
    sorted_roles = sorted(role_scores.items(), key=lambda x: x[1], reverse=True)

    return sorted_roles


# Test the career recommendation
if __name__ == "__main__":
    resume_path = "sample_resume.pdf"
    text = extract_text_from_pdf(resume_path)
    skills = extract_skills(text)

    recommendations = recommend_role(skills)

    print("===== CAREER RECOMMENDATION =====")
    print("Detected Skills:", skills)

    print("\nBest Role:", recommendations[0][0])
    print("\nAlternative Roles:")
    for role, score in recommendations[1:3]:
        print("-", role)
