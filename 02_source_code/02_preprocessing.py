import json

def load_courses(path="../01_dataset/courses.json"):
    with open(path, "r") as f:
        return json.load(f)

def build_course_texts(courses):
    """
    Combine each course's title, category, and difficulty into
    a single text string. This is the text that TF-IDF will vectorize.
    """
    return [
        f"{c['title']} {c['category']} {c['difficulty']}"
        for c in courses
    ]

if __name__ == "__main__":
    courses = load_courses()
    course_texts = build_course_texts(courses)

    print("Preprocessing complete.")
    print(f"\nExample — before:")
    print(courses[0])
    print(f"\nExample — after (combined text for TF-IDF):")
    print(course_texts[0])