
from pathlib import Path

import difflib
import joblib

from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager


# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
ARTIFACTS_DIR = BASE_DIR / "artifacts"


# Global variables
movies = None
similarity = None


# Load artifacts when application starts
@asynccontextmanager
async def lifespan(app: FastAPI):
    global movies, similarity

    movies = joblib.load(ARTIFACTS_DIR / "movies.pkl")
    similarity = joblib.load(ARTIFACTS_DIR / "similarity.pkl")

    print("Movie artifacts loaded successfully!")

    yield

    print("Application shutting down...")


# Create FastAPI application
app = FastAPI(
    title="Movie Recommendation API",
    description="Content-Based Movie Recommendation System using TF-IDF and Cosine Similarity",
    version="1.0.0",
    lifespan=lifespan
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Movie Recommendation API",
        "status": "Running"
    }


# Recommendation endpoint
@app.get("/recommend/{movie_name}")
def recommend_movie(movie_name: str, n: int = 10):

    if movies is None or similarity is None:
        raise HTTPException(
            status_code=503,
            detail="Recommendation engine is not ready"
        )

    if n < 1 or n > 50:
        raise HTTPException(
            status_code=400,
            detail="n must be between 1 and 50"
        )

    # Find closest movie title
    titles = movies["title"].tolist()

    close_matches = difflib.get_close_matches(
        movie_name,
        titles,
        n=1,
        cutoff=0.4
    )

    if not close_matches:
        raise HTTPException(
            status_code=404,
            detail="No matching movie found"
        )

    close_match = close_matches[0]

    # Find corresponding movie index
    movie_index = movies.loc[
        movies["title"] == close_match, "index"
    ].iloc[0]

    # Get similarity scores
    similarity_scores = list(
        enumerate(similarity[int(movie_index)])
    )

    # Sort movies by similarity
    sorted_movies = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Exclude the selected movie itself
    recommendations = []

    for index, score in sorted_movies:
        if index == int(movie_index):
            continue

        movie_title = movies.loc[
            movies["index"] == index, "title"
        ].iloc[0]

        recommendations.append({
            "title": movie_title,
            "similarity_score": round(float(score), 4)
        })

        if len(recommendations) == n:
            break

    return {
        "searched_movie": movie_name,
        "matched_movie": close_match,
        "recommendations": recommendations
    }

# searched movie 