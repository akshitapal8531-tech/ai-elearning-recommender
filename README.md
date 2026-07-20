# Intelligent Recommendation System for E-Learning Platforms

An AI/ML-based course recommendation system that suggests relevant
e-learning courses based on a student's stated interest, using
content-based filtering.

## Approach
- **Technique:** TF-IDF (Term Frequency-Inverse Document Frequency) +
  Cosine Similarity
- **Type:** Content-based filtering (no labeled training data required)
- Each course's title, category, and difficulty are combined into a
  single text representation, converted into a numerical vector, and
  compared against the student's query using cosine similarity to find
  the closest matches.