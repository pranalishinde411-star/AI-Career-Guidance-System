
# AI-Powered Career Guidance and Resume Intelligence System

## Project Overview

A Python-based AI and Machine Learning application that
analyzes resumes, recommends suitable career paths,
matches resumes with job descriptions and identifies
technical skill gaps.

## Technologies Used

- Python
- PyMuPDF
- NLTK
- spaCy
- Scikit-learn
- TF-IDF
- Cosine Similarity
- OpenAI API
- Pandas
- NumPy
- Matplotlib

## Main Features

1. Resume PDF extraction
2. NLP preprocessing
3. Candidate information extraction
4. Technical skill identification
5. Career recommendations
6. Job description matching
7. Skill gap analysis
8. Generative AI resume assistance
9. Interactive command-line chatbot
10. Model evaluation

## Installation

Install dependencies:

pip install -r requirements.txt

Download the spaCy model:

python -m spacy download en_core_web_sm

## Run the Application

Process a resume:

python src/main.py --resume data/resumes/sample_resume.pdf

Match a job description:

python src/main.py --job data/job_descriptions/JD001.txt

Start chatbot:

python src/main.py --chat

## Project Structure

data/
models/
reports/
sample_outputs/
src/

## API Configuration

Set OPENAI_API_KEY as an environment variable
when using the Generative AI features.

Never upload API keys to GitHub.

## Dataset

This project uses a synthetic academic career-role
dataset for demonstration and testing.

## Evaluation

Refer to the reports folder for evaluation results.
