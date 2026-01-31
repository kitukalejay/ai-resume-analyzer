import pandas as pd

def load_role_skills(role):
    role_map = {
        "Machine Learning Engineer": "data/ml_engineer_skills.csv",
        "Backend Developer": "data/backend_dev_skills.csv",
        "Software Developer": "data/software_dev_skills.csv",
        "IoT Engineer": "data/iot_engineer_skills.csv"
    }

    file_path = role_map.get(role)
    if not file_path:
        return []

    df = pd.read_csv(file_path)
    return df["skill"].tolist()


def calculate_role_based_score(found_skills, role):
    role_skills = load_role_skills(role)

    if not role_skills:
        return 0, [], []

    matched = set(found_skills).intersection(set(role_skills))
    missing = set(role_skills) - matched

    score = (len(matched) / len(role_skills)) * 100
    return round(score, 2), list(matched), list(missing)


def get_strength_level(score):
    if score >= 70:
        return "Excellent"
    elif score >= 40:
        return "Good"
    else:
        return "Needs Improvement"
