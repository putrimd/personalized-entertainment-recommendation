# Personalized Entertainment Recommendation

A machine-learning recommender for discovering movies and TV series based on taste, favorite titles, genres, and preferences.

**Status:** Work in progress.

## Objectives
- Build a reproducible data pipeline for title metadata and user ratings.
- Establish a popularity-based baseline.
- Develop content-based, collaborative, and hybrid recommenders.
- Evaluate top-K quality, catalog coverage, and diversity.
- Deliver an interactive Streamlit demo.

## Planned methods
1. Popularity ranking with Bayesian weighted rating.
2. Content-based filtering using TF-IDF and cosine similarity.
3. Collaborative filtering using nearest neighbors or matrix factorization.
4. Hybrid ranking with cold-start fallbacks.

Bayesian weighted rating:
WR = (v / (v + m)) * R + (m / (v + m)) * C

R = title mean rating; v = number of ratings; C = global mean; m = minimum-vote threshold.

## Data sources
- MovieLens: https://grouplens.org/datasets/movielens/ — user-item ratings.
- TMDB API: https://developer.themoviedb.org/docs — movie/TV metadata and posters.
- IMDb datasets: https://developer.imdb.com/non-commercial-datasets/ — aggregate ratings and vote counts.
- JustWatch: https://www.justwatch.com/ — potential streaming availability enrichment; verify access and terms first.

Document source, version, download date, and usage terms. Do not commit API keys or private data.

## Tech stack
Python, pandas, NumPy, scikit-learn, SciPy, Jupyter, Streamlit, pytest. Docker may be added for deployment.

## Repository structure
    app/                 Streamlit application
    data/                Local datasets (not committed)
      raw/
      processed/
    docs/                Methodology and architecture
    models/              Local model artifacts (not committed)
    notebooks/           Exploration and experiments
    src/recommendation/  Reusable recommendation logic
    tests/               Unit tests

## Getting started
Python 3.10+ recommended.

    git clone https://github.com/putrimd/personalized-entertainment-recommendation.git
    cd personalized-entertainment-recommendation
    python -m venv .venv

Activate the environment, then install and run:

    pip install -r requirements.txt
    streamlit run app/main.py

Copy .env.example to .env if API credentials are needed.

## Progress
- [x] Initialize repository scaffold and baseline function
- [ ] Download and document MovieLens data
- [ ] Explore data quality and rating distributions
- [ ] Evaluate popularity baseline
- [ ] Build content-based recommender
- [ ] Build collaborative recommender
- [ ] Develop hybrid ranking and cold-start handling
- [ ] Build and deploy interactive demo

See docs/methodology.md and docs/architecture.md.

## License
No license has been selected yet. Do not assume reuse permission until one is added.
