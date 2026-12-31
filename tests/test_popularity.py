import pandas as pd

from src.recommendation.popularity import bayesian_weighted_rating


def test_bayesian_weighted_rating_returns_ranked_results():
    ratings = pd.DataFrame({
        "movieId": [1, 1, 1, 2, 2, 3],
        "userId": [10, 11, 12, 10, 11, 10],
        "rating": [5.0, 5.0, 5.0, 4.0, 4.0, 3.0],
    })
    result = bayesian_weighted_rating(ratings, min_votes=2)
    assert list(result.columns) == [
        "movieId", "mean_rating", "vote_count", "weighted_rating"
    ]
    assert result.iloc[0]["movieId"] == 1
    assert result["weighted_rating"].is_monotonic_decreasing


def test_empty_input_returns_empty_result():
    ratings = pd.DataFrame(columns=["movieId", "userId", "rating"])
    assert bayesian_weighted_rating(ratings).empty
