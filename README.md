# AI-Powered Career Guidance and Resume Intelligence System

## Project Overview

A Python-based AI and Machine Learning application that analyzes resumes, extracts candidate information and technical skills, recommends suitable career paths, matches resumes with job descriptions, and identifies technical skill gaps. The system also provides AI-powered resume improvement suggestions and career guidance through an interactive command-line chatbot.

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
- Regular Expressions (Regex)

## Main Features

1. Resume PDF extraction
2. NLP preprocessing and text cleaning
3. Candidate information extraction
4. Technical skill identification
5. TF-IDF-based career recommendations
6. Job description matching
7. Skill gap analysis
8. Generative AI-based resume assistance
9. Interactive command-line chatbot
10. Model evaluation and performance analysis

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Download the spaCy English language model:

```bash
python -m spacy download en_core_web_sm
```

## Run the Application

Display available commands:

```bash
python src/main.py --help
```

Process a resume:

```bash
python src/main.py --resume data/resumes/sample_resume.pdf
```

Match a job description:

```bash
python src/main.py --job data/job_descriptions/JD001.txt
```

Start the interactive chatbot:

```bash
python src/main.py --chat
```

## Project Structure

```text
AI-Career-Guidance-System/
│
├── data/
│   ├── resumes/
│   ├── job_descriptions/
│   ├── career_roles.csv
│   └── job_descriptions.csv
│
├── models/
│   └── career_recommender.pkl
│
├── reports/
│   ├── career_recommendations.csv
│   ├── career_recommendations.json
│   ├── skill_gap_report.json
│   ├── evaluation_results.json
│   └── performance_report.csv
│
├── sample_outputs/
│   ├── sample_candidate_profile.json
│   ├── sample_career_recommendations.json
│   └── sample_skill_gap_report.json
│
├── src/
│   ├── main.py
│   ├── pdf_parser.py
│   ├── nlp_preprocessing.py
│   ├── skill_extractor.py
│   ├── career_recommender.py
│   ├── job_matcher.py
│   ├── genai_assistant.py
│   └── chatbot.py
│
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example
```

## API Configuration

Configure the `OPENAI_API_KEY` environment variable to enable Generative AI features.

The API key must be stored securely using environment variables or Colab Secrets.

Never upload API keys or confidential information to GitHub.

## Dataset

This project uses a synthetic academic career-role dataset containing sample career profiles and job descriptions for demonstration, recommendation and testing purposes.

The dataset includes multiple career domains such as Data Science, Artificial Intelligence, Python Development, Web Development, Embedded Systems, IoT and Cybersecurity.

## Evaluation

The system is evaluated using manually labelled test data and functional test cases.

Evaluation metrics include:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- Precision@5
- Recall@5

Refer to the `reports/` folder for generated evaluation results and performance analysis.

## Limitations

- Skill identification primarily uses predefined keywords and patterns.
- Scanned PDF resumes require OCR support.
- Career recommendations depend on the available dataset.
- Generative AI features require a valid API key and available API quota.
- Similarity scores indicate textual relevance, not guaranteed job eligibility.

## Future Scope

- Integrate OCR for scanned resumes.
- Expand the career-role and job-description datasets.
- Improve skill extraction using advanced NLP models.
- Add personalized learning roadmaps.
- Improve recommendation accuracy using larger labelled datasets.
- Integrate additional job-market information sources.

## Conclusion

The AI-Powered Career Guidance and Resume Intelligence System provides an integrated approach to resume analysis, career recommendations and job matching. By combining NLP, Machine Learning and Generative AI, it helps candidates understand their existing skills, identify skill gaps and explore suitable career opportunities.
