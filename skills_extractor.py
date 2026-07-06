SKILLS_DB = [
    "python", "java", "c++", "sql",
    "machine learning", "deep learning",
    "nlp", "ai", "html", "css",
    "javascript", "react", "django",
    "flask", "tensorflow", "pytorch"
]

def extract_skills(text):
    text = text.lower()
    skills_found = []

    for skill in SKILLS_DB:
        if skill in text:
            skills_found.append(skill)

    return list(set(skills_found))
