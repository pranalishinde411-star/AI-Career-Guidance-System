
import re
import json
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SKILL_DICTIONARY = [
    "python", "java", "c", "c++", "embedded c",
    "javascript", "typescript", "sql", "r",
    "machine learning", "deep learning",
    "artificial intelligence", "generative ai",
    "natural language processing", "nlp",
    "tensorflow", "pytorch", "scikit-learn",
    "pandas", "numpy", "statistics",
    "data analysis", "data visualization",
    "power bi", "tableau", "excel",
    "html", "css", "react", "node.js",
    "django", "flask", "rest api",
    "raspberry pi", "arduino", "microcontrollers",
    "uart", "usart", "spi", "i2c",
    "embedded systems", "sensors", "iot",
    "oscilloscope", "multimeter",
    "aws", "azure", "docker", "kubernetes",
    "jenkins", "linux", "git", "github",
    "mysql", "postgresql", "mongodb",
    "cybersecurity", "network security",
    "ethical hacking", "networking"
]


def extract_job_skills(job_text):

    found_skills = set()
    text = job_text.lower()

    for skill in SKILL_DICTIONARY:

        pattern = (
            r'(?<![a-z0-9])'
            + re.escape(skill)
            + r'(?![a-z0-9])'
        )

        if re.search(pattern, text):
            found_skills.add(skill)

    return found_skills


def get_candidate_skills(profile):

    skills = profile.get("technical_skills", {})
    result = set()

    for category, skill_list in skills.items():
        if isinstance(skill_list, list):
            result.update(
                str(skill).lower().strip()
                for skill in skill_list
            )

    return result


def match_job_description(profile_path, job_description):

    with open(profile_path, "r", encoding="utf-8") as file:
        profile = json.load(file)

    candidate_skills = get_candidate_skills(profile)
    required_skills = extract_job_skills(job_description)

    matched = candidate_skills.intersection(required_skills)
    missing = required_skills.difference(candidate_skills)

    match_percentage = (
        len(matched) / len(required_skills) * 100
        if required_skills else 0
    )

    report = {
        "required_skills": sorted(required_skills),
        "candidate_skills": sorted(candidate_skills),
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
        "skill_match_percentage": round(match_percentage, 2)
    }

    return report


def calculate_text_similarity(resume_text, job_description):

    vectorizer = TfidfVectorizer(stop_words="english")

    matrix = vectorizer.fit_transform([
        resume_text,
        job_description
    ])

    score = cosine_similarity(
        matrix[0:1],
        matrix[1:2]
    )[0][0] * 100

    return round(float(score), 2)


def save_gap_report(report, output_path):

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)
