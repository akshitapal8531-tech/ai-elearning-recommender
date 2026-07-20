import json

# Load the dataset
with open("../01_dataset/courses.json", "r") as f:
    courses = json.load(f)

print(f"Total courses in dataset: {len(courses)}")
print(f"\nSample course entry:")
print(courses[0])

# Show all unique categories
categories = set(course["category"] for course in courses)
print(f"\nUnique categories ({len(categories)}):")
for cat in sorted(categories):
    print(f"  - {cat}")

# Show difficulty distribution
difficulty_counts = {}
for course in courses:
    diff = course["difficulty"]
    difficulty_counts[diff] = difficulty_counts.get(diff, 0) + 1

print(f"\nDifficulty distribution:")
for diff, count in difficulty_counts.items():
    print(f"  {diff}: {count} courses")