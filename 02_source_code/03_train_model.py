import json
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer

def load_courses(path="../01_dataset/courses.json"):
    with open(path, "r") as f:
        return json.load(f)

def build_course_texts(courses):
    return [
        f"{c['title']} {c['category']} {c['difficulty']}"
        for c in courses
    ]

if __name__ == "__main__":
    courses = load_courses()
    course_texts = build_course_texts(courses)

    # Train (fit) the TF-IDF vectorizer on all course text
    vectorizer = TfidfVectorizer()
    course_vectors = vectorizer.fit_transform(course_texts)

    print(f"Model trained on {len(courses)} courses.")
    print(f"Vocabulary size: {len(vectorizer.vocabulary_)} unique words")
    print(f"Vector shape: {course_vectors.shape}")

    # Save the trained vectorizer and vectors so 04_prediction.py can reuse them
    with open("trained_model.pkl", "wb") as f:
        pickle.dump({
            "vectorizer": vectorizer,
            "course_vectors": course_vectors,
            "courses": courses
        }, f)

    print("\nModel saved to trained_model.pkl")