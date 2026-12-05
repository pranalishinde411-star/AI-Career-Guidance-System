
import os
import json
import joblib
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def prepare_candidate_text(profile):

    education = profile.get("education", [])
    certifications = profile.get("certifications", [])
    projects = profile.get("projects", [])
    experience = profile.get("work_experience", [])
    interests = profile.get("professional_interests", [])
    skills = profile.get("technical_skills", {})

    skill_text = []

    for category, skill_list in skills.items():
        if isinstance(skill_list, list):
            skill_text.extend(skill_list)

    return " ".join([
        " ".join(map(str, education)),
        " ".join(map(str, skill_text)),
        " ".join(map(str, certifications)),
        " ".join(map(str, projects)),
        " ".join(map(str, experience)),
        " ".join(map(str, interests))
    ]).lower()


def recommend_careers(profile_path, career_data_path, top_n=5):

    with open(profile_path, "r", encoding="utf-8") as file:
        profile = json.load(file)

    career_df = pd.read_csv(career_data_path)

    required_columns = [
        "job_role", "required_skills", "education",
        "experience", "interests", "description"
    ]

    if not all(column in career_df.columns for column in required_columns):
        raise ValueError("Career dataset is missing required columns.")

    candidate_text = prepare_candidate_text(profile)

    if not candidate_text.strip():
        raise ValueError("Candidate profile contains no information to compare.")

    career_documents = []

    for _, row in career_df.iterrows():
        document = " ".join(
            str(row[column]) for column in required_columns
        )
        career_documents.append(document.lower())

    documents = career_documents + [candidate_text]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    matrix = vectorizer.fit_transform(documents)

    scores = cosine_similarity(
        matrix[-1],
        matrix[:-1]
    ).flatten()

    career_df["similarity_score"] = scores
    career_df["match_percentage"] = (scores * 100).round(2)

    return career_df.sort_values(
        "similarity_score",
        ascending=False
    ).head(top_n)


def save_recommendation_model(career_df, candidate_text, model_path):

    documents = []

    for _, row in career_df.iterrows():
        documents.append(" ".join(
            str(row[column])
            for column in [
                "job_role", "required_skills", "education",
                "experience", "interests", "description"
            ]
        ).lower())

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    matrix = vectorizer.fit_transform(documents + [candidate_text])

    joblib.dump({
        "vectorizer": vectorizer,
        "career_vectors": matrix[:-1],
        "career_roles": career_df["job_role"].tolist()
    }, model_path)
