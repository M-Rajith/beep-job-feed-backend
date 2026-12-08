from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(
    title="BEEP Job Feed API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to BEEP Job Feed API"}


@app.get("/jobs")
def get_jobs(
    city: str = None,
    q: str = None,
    fresher_only: bool = True
):
    return search(
        load(),
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )