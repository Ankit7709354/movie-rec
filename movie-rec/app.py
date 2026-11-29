from pathlib import Path
import os

import numpy as np
import pandas as pd
import requests
import streamlit as st


# ----------------------------- Page setup -----------------------------
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide",
)

BASE_DIR = Path(__file__).resolve().parent
TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w500"


# ----------------------------- TMDB key -------------------------------
def get_tmdb_api_key() -> str:
    """Read the TMDB v3 API key from Streamlit Secrets or environment variables."""
    try:
        key = st.secrets.get("TMDB_API_KEY", "")
    except Exception:
        key = ""

    return str(key or os.getenv("TMDB_API_KEY", "")).strip()


# ----------------------------- Load data ------------------------------
@st.cache_data(show_spinner=False)
def load_data():
    movies_path = BASE_DIR / "movies.csv"
    similarity_path = BASE_DIR / "similarity.npz"

    if not movies_path.exists():
        raise FileNotFoundError(
            f"Missing {movies_path.name}. Keep it in the same folder as app.py."
        )
    if not similarity_path.exists():
        raise FileNotFoundError(
            f"Missing {similarity_path.name}. Keep it in the same folder as app.py."
        )

    movie_data = pd.read_csv(movies_path)

    required_columns = {"movie_id", "title"}
    missing_columns = required_columns.difference(movie_data.columns)
    if missing_columns:
        raise ValueError(f"movies.csv is missing columns: {', '.join(sorted(missing_columns))}")

    with np.load(similarity_path) as data:
        if "similarity" not in data.files:
            raise ValueError("similarity.npz must contain an array named 'similarity'.")
        similarity_matrix = data["similarity"]

    if similarity_matrix.ndim != 2:
        raise ValueError("The similarity matrix must be two-dimensional.")

    if similarity_matrix.shape != (len(movie_data), len(movie_data)):
        raise ValueError(
            "Dataset mismatch: movies.csv has "
            f"{len(movie_data)} rows, but similarity matrix shape is "
            f"{similarity_matrix.shape}. Upload matching files from the same package."
        )

    movie_data = movie_data.dropna(subset=["title", "movie_id"]).reset_index(drop=True)
    return movie_data, similarity_matrix


# ----------------------------- TMDB posters ---------------------------
@st.cache_data(show_spinner=False, ttl=3600)
def fetch_poster(movie_id: int, api_key: str):
    """Return (poster URL, error message). Never crash the recommendation UI."""
    if not api_key:
        return None, "TMDB API key is not configured."

    try:
        response = requests.get(
            f"https://api.themoviedb.org/3/movie/{int(movie_id)}",
            params={"api_key": api_key, "language": "en-US"},
            timeout=15,
        )

        if response.status_code == 401:
            return None, "TMDB rejected the API key (401). Check the v3 API key in Secrets."
        if response.status_code == 404:
            return None, f"TMDB movie ID {movie_id} was not found (404)."
        if response.status_code != 200:
            return None, f"TMDB returned HTTP {response.status_code}."

        poster_path = response.json().get("poster_path")
        if not poster_path:
            return None, "TMDB has no poster for this movie."

        return f"{TMDB_IMAGE_BASE}{poster_path}", None

    except requests.RequestException as exc:
        return None, f"Network error while contacting TMDB: {exc}"


# ----------------------------- Recommendations ------------------------
def recommend(movie_title, movie_data, similarity_matrix):
    matching_rows = movie_data.index[movie_data["title"] == movie_title].tolist()
    if not matching_rows:
        return []

    selected_index = matching_rows[0]
    scores = similarity_matrix[selected_index]

    # Sort by similarity, highest first, and skip the selected movie itself.
    ranked_indices = np.argsort(scores)[::-1]
    recommendations = []

    for index in ranked_indices:
        index = int(index)
        if index == selected_index:
            continue

        row = movie_data.iloc[index]
        recommendations.append(
            {
                "title": str(row["title"]),
                "movie_id": int(row["movie_id"]),
            }
        )
        if len(recommendations) == 5:
            break

    return recommendations


# ----------------------------- Main UI --------------------------------
st.title("🎬 Movie Recommendation System")
st.write("Choose a movie and discover five similar movies.")

# Show a clear error in the page if data files are absent or mismatched.
try:
    with st.spinner("Loading movie database..."):
        movies, similarity = load_data()
except Exception as exc:
    st.error(f"Could not load project data: {exc}")
    st.info(
        "Required files: app.py, movies.csv, and similarity.npz. "
        "All three must be in the same GitHub folder."
    )
    st.stop()

api_key = get_tmdb_api_key()
if not api_key:
    st.warning(
        "TMDB API key is not configured. Movie recommendations will still work, "
        "but posters cannot load until you add TMDB_API_KEY in Streamlit Secrets."
    )

movie_titles = movies["title"].astype(str).tolist()
selected_movie = st.selectbox(
    "Type or select a movie",
    options=movie_titles,
    index=0,
)

if st.button("🍿 Show Recommendations", type="primary", use_container_width=False):
    recommendations = recommend(selected_movie, movies, similarity)

    if not recommendations:
        st.warning("No recommendations were found for this movie.")
    else:
        st.subheader(f"Movies similar to {selected_movie}")
        columns = st.columns(5)
        poster_errors = []

        for column, movie in zip(columns, recommendations):
            poster_url, poster_error = fetch_poster(movie["movie_id"], api_key)

            with column:
                if poster_url:
                    st.image(poster_url, use_container_width=True)
                else:
                    st.info("Poster unavailable")

                st.markdown(f"**{movie['title']}**")

            if poster_error:
                poster_errors.append(poster_error)

        if poster_errors:
            # Keep the page readable; report a representative issue once.
            unique_errors = list(dict.fromkeys(poster_errors))
            st.caption("Poster note: " + unique_errors[0])
