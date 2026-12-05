
import os
import json
from openai import OpenAI


def create_client():

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY is not configured.")

    return OpenAI(api_key=api_key)


def generate_ai_response(profile, task):

    client = create_client()

    profile_text = json.dumps(profile, indent=2)

    prompt = f"""
You are an AI-powered career guidance assistant.

Use the following candidate profile:

{profile_text}

Task:
{task}

Instructions:
1. Use only facts supported by the candidate profile.
2. Never invent qualifications, skills, projects, experience or achievements.
3. Clearly identify missing information.
4. Give practical, beginner-friendly recommendations.
5. Use clear professional language.
6. Do not claim that the candidate is guaranteed to get a job.
"""

    response = client.responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        input=prompt
    )

    return response.output_text


def generate_professional_summary(profile):

    task = """
Generate a professional resume summary in approximately
80-100 words.

Include education, verified technical skills and project
experience only when available in the profile.
"""

    return generate_ai_response(profile, task)


def generate_resume_suggestions(profile):

    task = """
Analyze the candidate profile and provide:

1. Strengths.
2. Missing or unclear resume information.
3. Suggestions to improve project descriptions.
4. Technical skills that could be highlighted.
5. Five practical resume improvement suggestions.

Do not invent any achievements.
"""

    return generate_ai_response(profile, task)


def generate_skill_roadmap(profile, target_role):

    task = f"""
Create a learning roadmap for the target career:

{target_role}

Include:
1. Skills the candidate already has that are relevant.
2. Important skills that appear missing from the profile.
3. Recommended learning order.
4. Practical beginner projects.
5. Suggested learning resources or topics.

Organize the roadmap into stages.
Do not claim the candidate already knows missing skills.
"""

    return generate_ai_response(profile, task)


def answer_career_question(profile, question):

    task = f"""
Answer this candidate's career question:

{question}

Use their profile as context. Explain your reasoning,
identify uncertainty and provide practical next steps.
"""

    return generate_ai_response(profile, task)
