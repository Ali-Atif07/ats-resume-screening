skills_db = [
    "Python", "Machine Learning", "SQL", "Django", "Flask",
    "Pandas", "NumPy", "AWS", "Java", "C++", "JavaScript"
]

def extract_skills(text):
    """Find skills present in resume text."""
    text_lower = text.lower()
    return [skill for skill in skills_db if skill.lower() in text_lower]

def missing_skills(text):
    """Find skills from database not in resume text."""
    text_lower = text.lower()
    return [skill for skill in skills_db if skill.lower() not in text_lower]