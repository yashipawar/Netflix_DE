from bronze import bronze_ratings, bronze_movies
from silver import silver_ratings, silver_movies, silver_users
from gold import gold_fact_ratings, gold_dim_movies, gold_dim_users
from incremental import incremental_processing
from dq import dq_checks

def run_pipeline():
    print("Running Bronze Layer...")
    bronze_ratings.run()
    bronze_movies.run()

    print("Running Silver Layer...")
    silver_ratings.run()
    silver_movies.run()
    silver_users.run()

    print("Running Gold Layer...")
    gold_fact_ratings.run()
    gold_dim_movies.run()
    gold_dim_users.run()

    print("Running Incremental Processing...")
    incremental_processing.run()

    print("Running Data Quality Checks...")
    dq_checks.run()
