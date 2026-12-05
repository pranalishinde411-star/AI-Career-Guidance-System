
import os
import sys
import json
import argparse

PROJECT_PATH = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

SRC_PATH = os.path.join(PROJECT_PATH, "src")

sys.path.insert(0, SRC_PATH)

from pdf_parser import (
    validate_pdf,
    extract_resume_text,
    save_resume_text
)

from skill_extractor import (
    create_candidate_profile,
    save_candidate_profile
)

from career_recommender import recommend_careers

from job_matcher import match_job_description

from chatbot import start_chatbot


RESUME_FOLDER = os.path.join(
    PROJECT_PATH, "data", "resumes"
)

EXTRACTED_FOLDER = os.path.join(
    PROJECT_PATH, "data", "extracted_resumes"
)

PROFILE_FOLDER = os.path.join(
    PROJECT_PATH, "data", "candidate_profiles"
)

CAREER_DATA_PATH = os.path.join(
    PROJECT_PATH, "data", "career_roles.csv"
)

REPORT_FOLDER = os.path.join(
    PROJECT_PATH, "reports"
)


def setup_directories():

    for folder in [
        RESUME_FOLDER,
        EXTRACTED_FOLDER,
        PROFILE_FOLDER,
        REPORT_FOLDER
    ]:
        os.makedirs(folder, exist_ok=True)


def process_resume(pdf_path):

    print("\n[1] Validating resume PDF...")

    validate_pdf(pdf_path)

    print("[2] Extracting resume text...")

    resume_text = extract_resume_text(pdf_path)

    extracted_path = os.path.join(
        EXTRACTED_FOLDER, "extracted_resume.txt"
    )

    save_resume_text(resume_text, extracted_path)

    print("[3] Extracting candidate information...")

    profile = create_candidate_profile(resume_text)

    profile_path = os.path.join(
        PROFILE_FOLDER, "candidate_profile.json"
    )

    save_candidate_profile(profile, profile_path)

    print("\nResume processed successfully!")

    print("Candidate profile saved:", profile_path)

    return profile_path


def show_recommendations(profile_path):

    print("\n========== CAREER RECOMMENDATIONS ==========")

    results = recommend_careers(
        profile_path,
        CAREER_DATA_PATH,
        top_n=5
    )

    for index, (_, row) in enumerate(
        results.iterrows(), start=1
    ):

        print(f"\n{index}. {row['job_role']}")
        print(f"Similarity: {row['match_percentage']}%")


def match_job(profile_path, job_path):

    with open(job_path, "r", encoding="utf-8") as file:
        job_description = file.read()

    report = match_job_description(
        profile_path,
        job_description
    )

    output_path = os.path.join(
        REPORT_FOLDER, "integrated_skill_gap_report.json"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\n========== JOB MATCHING REPORT ==========")

    print("Matched skills:", report["matched_skills"])
    print("Missing skills:", report["missing_skills"])

    print(
        "Skill match percentage:",
        report["skill_match_percentage"],
        "%"
    )

    print("\nReport saved:", output_path)


def main():

    parser = argparse.ArgumentParser(
        description="AI Career Guidance and Resume Intelligence System"
    )

    parser.add_argument(
        "--resume",
        type=str,
        help="Path to candidate resume PDF"
    )

    parser.add_argument(
        "--job",
        type=str,
        help="Path to job description TXT file"
    )

    parser.add_argument(
        "--chat",
        action="store_true",
        help="Start interactive career chatbot"
    )

    args = parser.parse_args()

    setup_directories()

    print("\n==============================================")
    print(" AI-POWERED CAREER GUIDANCE SYSTEM")
    print("==============================================")

    if args.chat:
        start_chatbot()
        return

    if args.resume:

        profile_path = process_resume(
            args.resume
        )

        show_recommendations(profile_path)

        if args.job:
            match_job(profile_path, args.job)

        return

    if args.job:

        profile_path = os.path.join(
            PROFILE_FOLDER, "candidate_profile.json"
        )

        if not os.path.exists(profile_path):
            print("Please process a resume first.")
            return

        match_job(profile_path, args.job)
        return

    parser.print_help()


if __name__ == "__main__":
    main()
