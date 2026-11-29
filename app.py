from pathlib import Path
import os
import requests
import numpy as np
import pandas as pd
import streamlit as st

# ----------------------------- Page setup -----------------------------
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide",
)

TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w500"


def get_tmdb_api_key():
    """Read the TMDB key from Streamlit secrets or an environment variable."""
    try:
        key = st.secrets.get("TMDB_API_KEY", "")
    except Exception:
        key = ""

    return key or os.getenv("TMDB_API_KEY", "")


@st.cache_data(show_spinner=False, ttl=60 * 60)
def fetch_poster(movie_id, api_key):
    """Fetch a movie poster. Return a placeholder if TMDB has no poster or request fails."""
    if not api_key:
        return "https://placehold.co/500x750?text=Add+TMDB+API+Key"

    try:
        response = requests.get(
            f"https://api.themoviedb.org/3/movie/{int(movie_id)}",
            params={"api_key": api_key, "language": "en-US"},
            timeout=15,
        )

        if response.status_code != 200:
            return "https://placehold.co/500x750?text=Poster+Unavailable"

        poster_path = response.json().get("poster_path")
        if not poster_path:
            return "https://placehold.co/500x750?text=No+Poster"

        return f"{TMDB_IMAGE_BASE}{poster_path}"
    except (requests.RequestException, ValueError, TypeError):
        return "https://placehold.co/500x750?text=Poster+Unavailable"


@st.cache_data(show_spinner=False)
def load_data():
    movie_data = pd.read_csv("movies.csv")
    with np.load("similarity.npz") as data:
        similarity_matrix = data["similarity"]
    if len(movie_data) != similarity_matrix.shape[0]:
        raise ValueError(
            "Movie data and similarity matrix do not match. "
            "Use the matching movies.csv and similarity.npz files."
        )
    return movie_data, similarity_matrix


def recommend(movie_title, movie_data, similarity_matrix, api_key):
    matches = movie_data.index[movie_data["title"] == movie_title].tolist()
    if not matches:
        return []

    selected_index = matches[0]
    scores = similarity_matrix[selected_index]
    ranked_indices = np.argsort(scores)[::-1]

    results = []
    for movie_index in ranked_indices:
        if movie_index == selected_index:
            continue

        row = movie_data.iloc[int(movie_index)]
        results.append({
            "title": str(row["title"]),
            "poster": fetch_poster(row["movie_id"], api_key),
        })
        if len(results) == 5:
            break

    return results


st.title("🎬 Movie Recommendation System")
st.write("Choose a movie and discover five similar movies.")

try:
    movies, similarity = load_data()
except Exception as error:
    st.error(f"Could not load project data: {error}")
    st.stop()

api_key = get_tmdb_api_key()
if not api_key:
    st.warning(
        "TMDB API key is not configured. Recommendations will work, "
        "but posters will show placeholders until you add the key."
    )

selected_movie = st.selectbox(
    "Type or select a movie",
    movies["title"].dropna().astype(str).tolist(),
)

if st.button("Show Recommendations", type="primary"):
    with st.spinner("Finding similar movies..."):
        recommendations = recommend(selected_movie, movies, similarity, api_key)

    if not recommendations:
        st.info("No recommendations were found for this movie.")
    else:
        columns = st.columns(5)
        for column, item in zip(columns, recommendations):
            with column:
                st.image(item["poster"], use_container_width=True)
                st.markdown(f"**{item['title']}**")
