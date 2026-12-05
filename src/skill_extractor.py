
import re
import json
import os
import spacy


SKILL_DICTIONARY = {

    "Programming Languages": [
        "python", "java", "c", "c++", "javascript",
        "typescript", "embedded c", "sql", "r"
    ],

    "AI and Machine Learning": [
        "machine learning", "deep learning",
        "artificial intelligence", "generative ai",
        "natural language processing", "nlp",
        "tensorflow", "pytorch", "scikit-learn",
        "nltk", "spacy", "transformers", "llm"
    ],

    "Data Science": [
        "pandas", "numpy", "statistics",
        "data analysis", "data visualization",
        "power bi", "tableau", "excel"
    ],

    "Web Development": [
        "html", "css", "react", "node.js",
        "django", "flask", "rest api"
    ],

    "Embedded Systems": [
        "raspberry pi", "arduino", "microcontrollers",
        "uart", "usart", "spi", "i2c",
        "embedded systems", "sensors", "iot",
        "internet of things"
    ],

    "Electronics": [
        "oscilloscope", "multimeter",
        "buck converter", "boost converter",
        "digital electronics", "analog electronics"
    ],

    "Cloud and DevOps": [
        "aws", "azure", "docker",
        "kubernetes", "jenkins", "linux",
        "git", "github", "ci/cd"
    ],

    "Database": [
        "mysql", "postgresql", "mongodb",
        "oracle", "database management"
    ],

    "Cybersecurity": [
        "cybersecurity", "network security",
        "ethical hacking", "networking", "siem"
    ]
}


EDUCATION_KEYWORDS = [
    "btech", "b.tech", "be", "b.e",
    "mtech", "m.tech", "me", "m.e",
    "bca", "mca", "bsc", "msc", "mba",
    "bachelor", "master", "diploma", "phd",
    "computer engineering", "computer science",
    "electronics engineering", "information technology"
]


INTEREST_KEYWORDS = [
    "artificial intelligence", "machine learning",
    "data science", "embedded systems",
    "web development", "software development",
    "internet of things", "iot", "cybersecurity",
    "cloud computing", "electronics", "automation",
    "robotics", "natural language processing"
]


def load_spacy_model():

    try:
        return spacy.load("en_core_web_sm")

    except OSError:
        raise RuntimeError(
            "Install spaCy English model before running."
        )


def extract_contact_information(text):

    emails = re.findall(
        r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
        text
    )

    phones = re.findall(
        r'(?<!\w)(?:\+?\d{1,3}[-.\s]?)?(?:\d[-.\s]?){9,12}\d(?!\w)',
        text
    )

    return {
        "email": list(dict.fromkeys(emails)),
        "phone": list(dict.fromkeys(phones))
    }


def extract_candidate_name(text, nlp):

    doc = nlp(text[:10000])

    for entity in doc.ents:

        if entity.label_ == "PERSON":
            return entity.text.strip()

    for line in text.splitlines():

        line = line.strip()

        if line and len(line.split()) <= 5:
            return line

    return "Not identified"


def identify_skills(text):

    text_lower = text.lower()

    result = {}

    for category, skills in SKILL_DICTIONARY.items():

        matches = []

        for skill in skills:

            pattern = (
                r'(?<![a-z0-9])'
                + re.escape(skill)
                + r'(?![a-z0-9])'
            )

            if re.search(pattern, text_lower):
                matches.append(skill)

        if matches:
            result[category] = matches

    return result


def extract_education(text):

    results = []

    for line in text.splitlines():

        if any(
            keyword in line.lower()
            for keyword in EDUCATION_KEYWORDS
        ):
            if line.strip():
                results.append(line.strip())

    return list(dict.fromkeys(results))


def extract_section(text, section_names):

    lines = text.splitlines()
    results = []
    capture = False

    known_headings = [
        "education", "academic background",
        "technical skills", "skills",
        "projects", "personal projects",
        "certifications", "certificates",
        "experience", "work experience",
        "professional experience",
        "internship experience",
        "interests", "professional interests",
        "summary", "profile", "objective"
    ]

    pattern = re.compile(
        r'^[\s\-#]*(' +
        '|'.join(re.escape(s) for s in section_names) +
        r')[\s:|#\-]*$',
        re.IGNORECASE
    )

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if pattern.match(line):
            capture = True
            continue

        if capture and line.lower().strip(" :-") in known_headings:
            break

        if capture:
            results.append(line)

    return results


def extract_interests(text):

    result = []

    for interest in INTEREST_KEYWORDS:

        pattern = (
            r'(?<![a-z0-9])'
            + re.escape(interest)
            + r'(?![a-z0-9])'
        )

        if re.search(pattern, text.lower()):
            result.append(interest)

    return result


def create_candidate_profile(text):

    nlp = load_spacy_model()

    contact = extract_contact_information(text)

    profile = {

        "personal_information": {
            "name": extract_candidate_name(text, nlp),
            "email": contact["email"],
            "phone": contact["phone"]
        },

        "education": extract_education(text),

        "technical_skills": identify_skills(text),

        "certifications": extract_section(
            text,
            ["certifications", "certificates"]
        ),

        "projects": extract_section(
            text,
            ["projects", "personal projects", "academic projects"]
        ),

        "work_experience": extract_section(
            text,
            [
                "experience",
                "work experience",
                "professional experience",
                "internship experience"
            ]
        ),

        "professional_interests": extract_interests(text)
    }

    return profile


def save_candidate_profile(profile, output_path):

    os.makedirs(
        os.path.dirname(output_path),
        exist_ok=True
    )

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            profile,
            file,
            indent=4,
            ensure_ascii=False
        )

    return output_path


if __name__ == "__main__":

    print("Resume Skill Extraction Module")
    print("Import create_candidate_profile() to use.")
