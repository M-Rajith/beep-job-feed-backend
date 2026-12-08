from typing import Optional
from fastapi import FastAPI, Query
from pydantic import BaseModel
from jobfeed.feed import load, search

app = FastAPI(
    title="BEEP Job Feed API",
    version="1.1.0",
    debug=False
)


class JobResponse(BaseModel):
    id: str
    title: str
    company: str
    city: str
    experience: str
    posted_on: str
    url: str


@app.get("/")
def home():
    return {"message": "Welcome to BEEP Job Feed API"}


@app.get("/jobs", response_model=list[JobResponse])
def get_jobs(
    city: Optional[str] = Query(None, max_length=100),
    q: Optional[str] = Query(None, max_length=150),
    fresher_only: bool = True
):
    return search(
        load(),
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )
