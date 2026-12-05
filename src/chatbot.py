
import os
import sys
import json

PROJECT_PATH = "/content/AI_Career_Guidance_System"

sys.path.insert(
    0,
    os.path.join(PROJECT_PATH, "src")
)

from career_recommender import recommend_careers
from job_matcher import match_job_description


PROFILE_PATH = os.path.join(
    PROJECT_PATH,
    "data",
    "candidate_profiles",
    "candidate_profile.json"
)

CAREER_DATA_PATH = os.path.join(
    PROJECT_PATH,
    "data",
    "career_roles.csv"
)

JOB_FOLDER = os.path.join(
    PROJECT_PATH,
    "data",
    "job_descriptions"
)

REPORT_FOLDER = os.path.join(
    PROJECT_PATH,
    "reports"
)


def load_profile():

    with open(PROFILE_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def show_profile():

    profile = load_profile()

    print("\n========== CANDIDATE PROFILE ==========")

    print("\nEducation:")
    for item in profile.get("education", []):
        print("-", item)

    print("\nTechnical Skills:")

    for category, skills in profile.get(
        "technical_skills", {}
    ).items():

        print(f"\n{category}:")
        print(", ".join(skills))

    print("\nCertifications:")
    for item in profile.get("certifications", []):
        print("-", item)

    print("\nProjects:")
    for item in profile.get("projects", []):
        print("-", item)


def show_career_recommendations():

    results = recommend_careers(
        PROFILE_PATH,
        CAREER_DATA_PATH,
        top_n=5
    )

    print("\n========== CAREER RECOMMENDATIONS ==========")

    for index, (_, row) in enumerate(
        results.iterrows(), start=1
    ):

        print(f"\n{index}. {row['job_role']}")
        print(f"Match Score: {row['match_percentage']}%")


def analyze_job():

    files = [
        file for file in os.listdir(JOB_FOLDER)
        if file.lower().endswith(".txt")
    ]

    if not files:
        print("No job description files found.")
        return

    print("\nAvailable job descriptions:")

    for index, filename in enumerate(files, start=1):
        print(f"{index}. {filename}")

    try:
        choice = int(input("\nSelect a job description: "))

        if choice < 1 or choice > len(files):
            print("Invalid selection.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    selected_file = os.path.join(
        JOB_FOLDER, files[choice - 1]
    )

    with open(selected_file, "r", encoding="utf-8") as file:
        job_text = file.read()

    report = match_job_description(
        PROFILE_PATH,
        job_text
    )

    print("\n========== JOB MATCH REPORT ==========")

    print("\nRequired Skills:")
    print(report["required_skills"])

    print("\nMatched Skills:")
    print(report["matched_skills"])

    print("\nMissing Skills:")
    print(report["missing_skills"])

    print(
        "\nSkill Match Percentage:",
        report["skill_match_percentage"],
        "%"
    )

    output_path = os.path.join(
        REPORT_FOLDER, "chatbot_job_match.json"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\nReport saved successfully!")


def mock_career_answer(question):

    profile = load_profile()

    print("\n[MOCK MODE] AI API is currently unavailable.")

    skills = profile.get("technical_skills", {})

    print("\nYour recorded technical skills:")

    for category, skill_list in skills.items():
        print(f"{category}: {', '.join(skill_list)}")

    print("\nYour question:", question)

    print(
        "\nFor personalized AI-generated answers, "
        "connect an active API account."
    )


def start_chatbot():

    print("\n==========================================")
    print(" AI-POWERED CAREER GUIDANCE CHATBOT")
    print("==========================================")

    while True:

        print("\nChoose an option:")

        print("1. View Candidate Profile")
        print("2. Career Recommendations")
        print("3. Job Description Matching")
        print("4. Ask a Career Question")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            show_profile()

        elif choice == "2":
            show_career_recommendations()

        elif choice == "3":
            analyze_job()

        elif choice == "4":

            question = input(
                "\nEnter your career question: "
            ).strip()

            if question:
                mock_career_answer(question)
            else:
                print("Please enter a question.")

        elif choice == "5":
            print("\nThank you for using the Career Guidance System!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    start_chatbot()
