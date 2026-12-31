# Methodology

## Popularity baseline
Compare rating count, average rating, and Bayesian weighted rating. Bayesian shrinkage prevents titles with very few perfect ratings from automatically dominating.

## Content-based filtering
Represent titles using genres, keywords, overview, and optionally cast/director. Apply TF-IDF to text and cosine similarity to retrieve related titles. Assess metadata completeness.

## Collaborative filtering
Build a user-item interaction matrix from MovieLens. Explore user/item nearest neighbors and matrix factorization. Prevent leakage by fitting transformations only on training data.

## Hybrid recommendation
Combine normalized content, collaborative, and popularity scores. Use fallbacks when a user or title has sparse interaction data.

## Evaluation
Track Precision@K, Recall@K, NDCG@K, catalog coverage, and intra-list diversity. Define relevance and train/test split strategy before model comparison.

## Cold start
MovieLens users are dataset users, not users of the deployed app. For new app users, collect favorite titles or genres and map them to the catalog. TV-series coverage may need a separate metadata source.
