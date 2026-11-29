# Movie Recommendation System

Streamlit movie recommender using a precomputed similarity matrix and TMDB posters.

## Files
- `app.py`: Streamlit application
- `movies.csv`: movie IDs and titles
- `similarity.npz`: compressed similarity matrix aligned row-for-row with `movies.csv`
- `requirements.txt`: dependencies

## Run locally
```bash
python -m venv .venv
# Git Bash on Windows:
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## TMDB API key
Create a `.streamlit/secrets.toml` file:
```toml
TMDB_API_KEY = "YOUR_NEW_TMDB_V3_API_KEY"
```
Never commit `secrets.toml`. It is excluded by `.gitignore`.

For Streamlit Community Cloud, open App settings → Secrets and add the same TOML line.

**Security:** If an API key was previously pasted into source code or chat, revoke it and generate a new key before deployment.
