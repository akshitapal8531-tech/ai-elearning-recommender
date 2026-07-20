# Project Report: Intelligent Recommendation System for E-Learning Platforms

## Problem Statement
Students often struggle to find relevant courses from large catalogs.
This project builds a content-based recommendation system that suggests
courses matching a student's stated interest.

## Approach
The system uses **TF-IDF (Term Frequency-Inverse Document Frequency)**
to convert course text (title, category, difficulty) into numerical
vectors, and **cosine similarity** to measure how closely a student's
query matches each course. This is a content-based filtering approach —
it requires no labeled training data or user history, only the course
catalog itself.

## Dataset
25 sample e-learning courses across 10 categories (Web Development,
Machine Learning, Cybersecurity, Data Science, etc.), each with a
title, category, difficulty level, duration, and rating.

## Pipeline
1. **Data Exploration** — loaded and analyzed the dataset (category and
   difficulty distribution)
2. **Preprocessing** — combined each course's title, category, and
   difficulty into a single text representation
3. **Model Training** — fit a TF-IDF vectorizer on all course text,
   producing a 25 x 73 vector matrix (25 courses, 73 unique vocabulary
   words), and saved the trained model
4. **Prediction** — for a given query, transformed it into the same
   vector space and ranked courses by cosine similarity

## Results
The system correctly ranked relevant courses at the top across multiple
test queries:
- "web development as a beginner" → correctly surfaced beginner web
  development courses
- "advanced machine learning topics" → correctly surfaced ML/Deep
  Learning courses, with unrelated courses scoring 0.00
- "cybersecurity" → correctly surfaced both cybersecurity courses with
  high scores (0.44, 0.45)

## Limitation Discovered
Querying "cybersecurity for beginners" initially failed to surface
cybersecurity courses, because the common word "beginners" appears
across many unrelated course titles and diluted the similarity score.
This is a known limitation of TF-IDF with short, common-word-heavy
queries, and highlights a direction for future improvement (e.g.
stopword tuning or weighting rare terms more heavily).

## Conclusion
The recommendation system successfully demonstrates content-based
filtering using classical NLP/ML techniques, producing relevant,
explainable results without requiring any training labels.