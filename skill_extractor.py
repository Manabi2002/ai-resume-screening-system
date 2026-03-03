SKILLS = [
    "python", "java", "sql", "azure", "docker",
    "fastapi", "react", "mongodb", "machine learning",
    "flask", "node.js", "express", "kubernetes"
]

def extract_skills(text):
    text = text.lower()
    found_skills = set()

    for skill in SKILLS:
        if skill in text:
            found_skills.add(skill)

    return found_skills


# TEST BLOCK
if __name__ == "__main__":
    resume_text = "Python developer with FastAPI and Azure experience"
    jd_text = "Looking for backend engineer with Python, Docker, and Azure"

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    missing_skills = jd_skills - resume_skills

    print("Resume Skills:", resume_skills)
    print("JD Skills:", jd_skills)
    print("Missing Skills:", missing_skills)