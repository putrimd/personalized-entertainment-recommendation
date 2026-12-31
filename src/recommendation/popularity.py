"""Popularity-based recommendation baseline."""
import pandas as pd


def bayesian_weighted_rating(
    ratings: pd.DataFrame,
    movie_col: str = "movieId",
    user_col: str = "userId",
    rating_col: str = "rating",
    min_votes: int = 100,
) -> pd.DataFrame:
    """Rank titles using Bayesian weighted rating."""
    required = {movie_col, user_col, rating_col}
    missing = required.difference(ratings.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if min_votes < 0:
        raise ValueError("min_votes must be non-negative")
    columns = [movie_col, "mean_rating", "vote_count", "weighted_rating"]
    if ratings.empty:
        return pd.DataFrame(columns=columns)

    global_mean = ratings[rating_col].mean()
    if pd.isna(global_mean):
        raise ValueError("Rating column must contain numeric values")

    result = (
        ratings.groupby(movie_col)
        .agg(mean_rating=(rating_col, "mean"), vote_count=(user_col, "nunique"))
        .reset_index()
    )
    if min_votes == 0:
        result["weighted_rating"] = result["mean_rating"]
    else:
        total = result["vote_count"] + min_votes
        result["weighted_rating"] = (
            result["vote_count"] / total * result["mean_rating"]
            + min_votes / total * global_mean
        )
    return result.sort_values(
        ["weighted_rating", "vote_count"], ascending=[False, False]
    ).reset_index(drop=True)
