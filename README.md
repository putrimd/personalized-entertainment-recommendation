# Personalized Entertainment Recommendation System

An ML-powered recommendation platform for personalized movie and TV series discovery.

<kbd>Python</kbd> <kbd>Machine Learning</kbd> <kbd>Recommendation System</kbd> <kbd>TMDB API</kbd>

«🚧 WORK IN PROGRESS

This project is currently under development. Features, recommendation models, and application architecture are subject to improvement.»

## 1. Business Problem

With thousands of movies and TV series available across multiple streaming platforms, users often experience difficulty finding content that matches their interests and preferences.

This creates decision fatigue, reduces content discovery efficiency, and potentially impacts user engagement and retention.

Additionally, users may struggle to identify which streaming platforms provide access to their preferred movies and TV series.

## 2. Project Objectives

This project aims to develop a personalized entertainment recommendation system that:

- Recommends movies and TV series based on individual user preferences.
- Implements multiple recommendation approaches, including Popularity-Based, Content-Based, and Collaborative Filtering.
- Develops a Hybrid Recommendation System to improve recommendation relevance.
- Provides rating-based rankings using Bayesian Weighted Rating.
- Integrates streaming availability information across platforms.
- Evaluates recommendation performance using relevant ranking metrics.

### Expected Business Impact:

- Improve user engagement and retention.
- Reduce decision fatigue in entertainment discovery.
- Enable personalized marketing opportunities.
- Create potential partnership and affiliate opportunities with streaming platforms.
- Generate insights into entertainment preferences and trends.

## 3. Dataset

| Dataset | Purpose | Source |
| :--- | :--- | :--- |
| MovieLens | User ratings and interactions | [GroupLens](https://grouplens.org/datasets/movielens/) |
| TMDB API | Movie and TV series metadata | [TMDB](https://developer.themoviedb.org/docs) |
| IMDb Datasets | Ratings and vote counts | [IMDb](https://developer.imdb.com/non-commercial-datasets/) |
| Netflix Top 10 | Streaming popularity trends | [Netflix](https://www.netflix.com/tudum/top10) |


### Key data features:

- User ID and Movie ID
- User ratings and rating counts
- Movie and TV series titles
- Genres and keywords
- Overview and release year
- Popularity scores
- Streaming platform availability

Note: Dataset availability, licensing, and API access restrictions will be considered during development.

## 4. Tech Stack

| Category | Tools |
| :--- | :--- |
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Recommendation Algorithms | TF-IDF, Cosine Similarity, KNN, SVD |
| Data Sources | MovieLens, TMDB API |
| Database | PostgreSQL |
| Backend | FastAPI |
| Frontend | Streamlit |
| Deployment | Docker, Cloud Platform |
| Version Control | Git, GitHub |


## 5. References

1. "MovieLens Dataset – GroupLens Research" (https://grouplens.org/datasets/movielens/)
2. "TMDB API Documentation" (https://developer.themoviedb.org/docs)
3. "IMDb Non-Commercial Datasets" (https://developer.imdb.com/non-commercial-datasets/)
4. "Netflix Top 10" (https://www.netflix.com/tudum/top10)
5. Ricci, F., Rokach, L., & Shapira, B. – Recommender Systems Handbook.

## 6. Work Progress

- [ ] Data collection from MovieLens and TMDB.
- [ ] Data cleaning and preprocessing.
- [ ] Exploratory Data Analysis (EDA).
- [ ] Popularity-Based Recommendation.
- [ ] Bayesian Weighted Rating implementation.
- [ ] Content-Based Filtering.
- [ ] Collaborative Filtering.
- [ ] Hybrid Recommendation System.
- [ ] Model evaluation and comparison.
- [ ] Streaming platform availability integration.
- [ ] Backend API development.
- [ ] Interactive application development.
- [ ] Dockerization and deployment.

---

Project Status: Work in Progress

Goal: Building an end-to-end personalized entertainment recommendation platform using Machine Learning.