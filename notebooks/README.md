# Notebooks

Suggested sequence:
1. 01_data_understanding — inspect schema, missing values, duplicates, rating distribution, and user/item activity.
2. 02_popularity_baseline — compare mean-rating and Bayesian weighted-rating rankings.
3. 03_content_based — build metadata features and cosine-similarity recommendations.
4. 04_collaborative_filtering — experiment with user-item neighbors or matrix factorization.
5. 05_hybrid_evaluation — combine approaches and evaluate top-K quality.

Keep reusable logic in src/. Use notebooks for exploration and explanation. Avoid committing large raw datasets.
