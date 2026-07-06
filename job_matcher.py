from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(resume_text, job_texts):
    vectorizer = TfidfVectorizer(stop_words="english")

    vectors = vectorizer.fit_transform(
        [resume_text] + job_texts
    )

    similarity_scores = cosine_similarity(
        vectors[0:1], vectors[1:]
    )

    return similarity_scores[0]
