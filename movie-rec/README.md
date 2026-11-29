<<<<<<< HEAD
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
=======
# Movie Recommendation System --- Free Deployment Guide

## Project files

This deploy-ready folder contains:

-   `app.py` --- Streamlit application.
-   `movies.csv` --- movie IDs and titles used by the app.
-   `similarity.npz` --- compressed similarity matrix.
-   `requirements.txt` --- Python dependencies.
-   `.gitignore` --- excludes local secrets and virtual environments.

The original `similarity.pkl` was about 176 MiB. It has been converted
to a compressed `float32` NumPy file (`similarity.npz`) of about 31 MiB
so it can be pushed to GitHub without crossing GitHub's 100 MB per-file
limit.

## 1. Put the folder in the right place

Extract/copy these files into:

`C:\ap\AI\movie rec`

The folder should look like:

``` text
C:\ap\AI\movie rec\
    app.py
    movies.csv
    similarity.npz
    requirements.txt
    .gitignore
    README.md
```

Do not upload the old `similarity.pkl`, `movie_dict.pkl`, CSV training
source files, or the misspelled `requiremnts.txt` for this deployment.
The app uses `movies.csv` and `similarity.npz`.

## 2. Test locally first (Git Bash)

Open Git Bash and run:

``` bash
cd "/c/ap/AI/movie rec"
python -m venv .venv
source .venv/Scripts/activate
python -m pip install --upgrade pip
>>>>>>> c73e033a5f68d50bb305a9e7711ad3af1380ebf3
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

<<<<<<< HEAD
## TMDB API key
Create a `.streamlit/secrets.toml` file:
```toml
TMDB_API_KEY = "YOUR_NEW_TMDB_V3_API_KEY"
```
Never commit `secrets.toml`. It is excluded by `.gitignore`.

For Streamlit Community Cloud, open App settings → Secrets and add the same TOML line.

**Security:** If an API key was previously pasted into source code or chat, revoke it and generate a new key before deployment.
=======
The app should open at `http://localhost:8501`.

To stop it, press `Ctrl+C` in the terminal.

## 3. Add your TMDB API key safely

The original uploaded `app.py` contained a hard-coded TMDB API key.
Treat that key as exposed: regenerate/revoke it in your TMDB account,
then use the new key. Never commit the key to GitHub or paste it into a
public file.

For local testing, create this file:

`.streamlit/secrets.toml`

Its contents should be:

``` toml
TMDB_API_KEY = "PASTE_YOUR_NEW_TMDB_V3_API_KEY_HERE"
```

The `.gitignore` file excludes this secrets file. Do not remove that
rule and do not upload `secrets.toml`.

If you do not add the key, the recommendation algorithm still runs, but
poster images will show placeholders.

## 4. Create a GitHub repository

1.  Sign in to GitHub.
2.  Create a new repository, for example `movie-recommendation-system`.
3.  Choose **Public** if you want to use the simplest Streamlit
    Community Cloud setup.
4.  Do not initialize it with another README if you already have this
    project folder ready.

## 5. Push the project using Git Bash

Run these commands from the project folder:

``` bash
cd "/c/ap/AI/movie rec"
git init
git add app.py movies.csv similarity.npz requirements.txt .gitignore README.md
git status
git commit -m "Prepare movie recommendation app for deployment"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/movie-recommendation-system.git
git push -u origin main
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub username. If `origin`
already exists, use this instead of `git remote add origin`:

``` bash
git remote set-url origin https://github.com/YOUR_GITHUB_USERNAME/movie-recommendation-system.git
```

If Git says your name/email is not configured, run:

``` bash
git config --global user.name "Your Name"
git config --global user.email "YOUR_GITHUB_EMAIL"
```

Then repeat the commit and push commands.

## 6. Deploy free on Streamlit Community Cloud

1.  Open https://share.streamlit.io/
2.  Sign in with the same GitHub account.
3.  Select **Create app** / **Deploy an app**.
4.  Choose your repository: `movie-recommendation-system`.
5.  Branch: `main`.
6.  Main file path: `app.py`.
7.  Open **Advanced settings** (if shown) and add this secret:

``` toml
TMDB_API_KEY = "PASTE_YOUR_NEW_TMDB_V3_API_KEY_HERE"
```

8.  Click **Deploy**.

Streamlit will build the app and provide a public address ending in
`.streamlit.app`. First deployment can take a few minutes.

## 7. Updating the app later

After editing files locally:

``` bash
cd "/c/ap/AI/movie rec"
git add .
git commit -m "Update movie recommender"
git push
```

Streamlit Community Cloud will redeploy from the updated GitHub commit.

## Troubleshooting

-   **`ModuleNotFoundError`**: activate `.venv` and run
    `python -m pip install -r requirements.txt`.
-   **No poster / Poster Unavailable**: check the TMDB key in local
    `.streamlit/secrets.toml` or Streamlit Cloud app Secrets. Confirm it
    is a TMDB v3 API key, not an access token.
-   **GitHub rejects a file over 100 MB**: make sure you are adding
    `similarity.npz`, not the old `similarity.pkl`.
-   **App cannot load data**: keep `movies.csv` and `similarity.npz` in
    the same folder as `app.py`. Do not mix them with files from another
    version of the dataset.
-   **`remote origin already exists`**: use
    `git remote set-url origin ...` as shown above.

## Cost

Streamlit Community Cloud has a free tier. It is suitable for a
portfolio/demo app, but free hosting has usage and resource limits and
is not a guarantee of always-on production hosting. TMDB API usage is
subject to TMDB's own terms and limits.
>>>>>>> c73e033a5f68d50bb305a9e7711ad3af1380ebf3
