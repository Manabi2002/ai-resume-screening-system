from sklearn.metrics.pairwise import cosine_similarity
from embedding import get_embedding

print("Matcher started...")

def calculate_match_score(resume_text, jd_text):
    resume_embedding = get_embedding(resume_text)
    jd_embedding = get_embedding(jd_text)

    score = cosine_similarity(
        [jd_embedding],
        [resume_embedding]
    )[0][0]

    return round(score * 100, 2)


# Direct test (no __main__ block for now)
resume_text = "Python developer with FastAPI and Azure experience"
jd_text = "Looking for backend engineer with Python and API experience"

match_score = calculate_match_score(resume_text, jd_text)

print("Match Score:", match_score, "%")
