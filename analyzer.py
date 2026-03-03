import os
from resume_parser import extract_text_from_pdf
from matcher import calculate_match_score
from skill_extractor import extract_skills


def analyze_resume(resume_path, jd_text):
    resume_text = extract_text_from_pdf(resume_path)
    match_score = calculate_match_score(resume_text, jd_text)

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)
    missing_skills = jd_skills - resume_skills

    return {
        "file_name": resume_path,
        "match_score": match_score,
        "missing_skills": missing_skills
    }


def rank_resumes(folder_path, jd_text):
    results = []

    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            full_path = os.path.join(folder_path, file)
            result = analyze_resume(full_path, jd_text)
            results.append(result)

    results.sort(key=lambda x: x["match_score"], reverse=True)

    return results


if __name__ == "__main__":
    jd_text = """
    Looking for backend engineer with Python, FastAPI, Azure and Docker experience.
    """

    results = rank_resumes("resumes", jd_text)

    print("\n===== Resume Ranking Results =====\n")

    for idx, res in enumerate(results, 1):
        print(f"{idx}. {res['file_name']} – {res['match_score']}%")
        print(f"   Missing Skills: {res['missing_skills']}\n")