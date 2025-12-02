dq_rules = {
    "gold_fact_ratings": {
        "not_null": ["userId", "movieId", "rating", "rating_timestamp"],
        "range": {"rating": [1, 5]},
        "unique": ["userId", "movieId", "rating_timestamp"]
    },
    "gold_dim_users": {
        "not_null": ["userId"],
        "unique": ["userId"]
    },
    "gold_dim_movies": {
        "not_null": ["movieId", "title_clean", "year"],
        "unique": ["movieId"]
    }
}
