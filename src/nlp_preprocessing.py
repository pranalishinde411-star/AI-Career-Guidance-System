
import re
import json
import os
import nltk

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from collections import Counter


# Initialize NLP components
lemmatizer = WordNetLemmatizer()


def clean_resume_text(text):

    text = text.lower()

    # Preserve technical expressions
    text = text.replace("c++", " cpp ")
    text = text.replace("c#", " csharp ")
    text = text.replace(".net", " dotnet ")
    text = text.replace("node.js", " nodejs ")
    text = text.replace("ci/cd", " cicd ")

    text = re.sub(r'https?://\S+|www\.\S+', ' ', text)
    text = re.sub(r'\S+@\S+', ' ', text)
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)

    return text.strip()


def tokenize_text(text):

    return word_tokenize(text)


def remove_stopwords(tokens):

    stop_words = set(stopwords.words("english"))

    return [
        word for word in tokens
        if word not in stop_words and len(word) > 1
    ]


def lemmatize_tokens(tokens):

    return [
        lemmatizer.lemmatize(word)
        for word in tokens
    ]


def extract_keywords(tokens, top_n=20):

    frequency = Counter(tokens)

    return frequency.most_common(top_n)


def preprocess_resume(text):

    cleaned = clean_resume_text(text)

    tokens = tokenize_text(cleaned)

    filtered = remove_stopwords(tokens)

    lemmatized = lemmatize_tokens(filtered)

    keywords = extract_keywords(lemmatized)

    return {
        "cleaned_text": cleaned,
        "tokens": tokens,
        "filtered_tokens": filtered,
        "lemmatized_tokens": lemmatized,
        "keywords": keywords
    }


def save_processed_data(results, output_folder):

    os.makedirs(output_folder, exist_ok=True)

    text_path = os.path.join(
        output_folder,
        "processed_resume.txt"
    )

    json_path = os.path.join(
        output_folder,
        "processed_resume.json"
    )

    with open(text_path, "w", encoding="utf-8") as file:
        file.write(" ".join(results["lemmatized_tokens"]))

    serializable_results = dict(results)

    serializable_results["keywords"] = [
        {"word": word, "frequency": count}
        for word, count in results["keywords"]
    ]

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(serializable_results, file, indent=4)

    return text_path, json_path


if __name__ == "__main__":

    print("NLP Preprocessing Module")
    print("Import preprocess_resume() to process resume text.")
