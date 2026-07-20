import pickle
from sklearn.metrics.pairwise import cosine_similarity

def load_model(path="../03_models/trained_model.pkl"):
    with open(path, "rb") as f:
        return pickle.load(f)

def recommend(query, model, top_n=5):
    vectorizer = model["vectorizer"]
    course_vectors = model["course_vectors"]
    courses = model["courses"]

    # Convert the user's query into the same vector space as the courses
    query_vector = vectorizer.transform([query])

    # Compare the query against every course
    scores = cosine_similarity(query_vector, course_vectors)[0]

    ranked = sorted(zip(courses, scores), key=lambda pair: pair[1], reverse=True)
    return ranked[:top_n]

if __name__ == "__main__":
    model = load_model()

    test_queries = [
        "I want to learn web development as a beginner",
        "advanced machine learning topics",
        "cybersecurity"
    ]

    for query in test_queries:
        print(f"\nQuery: \"{query}\"")
        print("-" * 50)
        results = recommend(query, model)
        for course, score in results:
            print(f"{course['title']} — {course['category']}, {course['difficulty']} (score: {score:.2f})")