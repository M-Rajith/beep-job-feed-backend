# Pehla Kadam - Job Feed

A responsive job discovery platform developed for the BEEP Engineering Hiring Task, featuring a Python FastAPI backend and a mobile-first frontend.

## Live Demo

- Frontend: https://beep-job-feed-backend-xi.vercel.app/
- GitHub: https://github.com/M-Rajith/beep-job-feed-backend

## Technology Stack

- Frontend: HTML5, CSS3, JavaScript
- Backend: Python, FastAPI, Uvicorn
- Data Source: JSON (325 fictional job posts)
- Testing: Pytest, HTTPX
- Security Analysis: Bandit, pip-audit
- Version Control: Git, GitHub
- Deployment: Vercel

## Features

### Backend

- Case-insensitive city normalization
- Minimum experience calculation
- Duplicate job removal
- City and role filtering
- Fresher eligibility filtering
- Newest-first sorting
- REST API endpoints
- Query-length validation
- Explicit API response schemas

### Frontend

- Responsive mobile-first interface
- Real-time job search
- Dynamic city filtering
- Job result count
- Clear filters functionality
- Job information cards
- Loading and empty-result states
- Direct JSON dataset integration

## Bugs Fixed

| Bug | Solution |
|---|---|
| Case-sensitive city aliases | Normalize input before alias lookup |
| Incorrect experience calculation | Return minimum numeric value |
| Duplicate job listings | Normalize company, title and city |

All original tests were preserved without modification.

## Project Structure

```text
job-feed-starter/
├── data/
│   └── jobs.json
├── frontend/
│   ├── data/
│   │   └── jobs.json
│   ├── index.html
│   └── vercel.json
├── jobfeed/
│   ├── __init__.py
│   ├── feed.py
│   └── api.py
├── tests/
│   ├── test_feed.py
│   └── test_security_audit.py
├── index.html
├── ISSUE.md
├── NOTES.md
├── README.md
├── requirements.txt
└── .gitignore
```

## Local Setup

Clone the repository:

```bash
git clone https://github.com/M-Rajith/beep-job-feed-backend.git
cd beep-job-feed-backend
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run automated tests:

```bash
python -m pytest -q
```

Start the backend:

```bash
python -m uvicorn jobfeed.api:app --reload
```

Backend URL: http://127.0.0.1:8000

Swagger documentation: http://127.0.0.1:8000/docs

Start the frontend in a separate terminal:

```bash
python -m http.server 5500 --directory frontend
```

Frontend URL: http://localhost:5500

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /jobs | Fresher job feed |
| GET | /jobs?city=Pune | Filter by city |
| GET | /jobs?q=analyst | Search by role |
| GET | /jobs?city=Pune&q=analyst | Combined filtering |
| GET | /jobs?fresher_only=false | Include all experience levels |
| GET | /docs | Interactive API documentation |

## Testing Results

| Metric | Result |
|---|---|
| Original tests | 3 passed |
| Additional tests | 29 passed |
| Total tests | 32 passed |
| Failed tests | 0 |
| Recorded execution time | 1.59 seconds |
| Bandit security findings | 0 |
| Backend lines scanned | 83 |

## Security Testing

The automated tests cover:

- SQL injection inputs
- Cross-site scripting inputs
- Path traversal inputs
- Sensitive response field exposure
- Unsupported HTTP methods
- Invalid Boolean parameters
- Excessive query lengths
- Input data mutation
- Search accuracy and sorting

The application uses a JSON dataset instead of a SQL database. No SQL queries are executed.

Query-length restrictions and explicit response schemas were implemented to reduce security risks.

## Security Scanning

Install the security tools:

```bash
python -m pip install bandit pip-audit
```

Run static security analysis:

```bash
python -m bandit -r jobfeed
```

Run dependency vulnerability scanning:

```bash
python -m pip_audit -r requirements.txt
```

## Deployment

The frontend is deployed on Vercel using the frontend directory as the project root.

The frontend reads the fictional JSON dataset directly and does not require a running backend server.

The backend can be started locally using Uvicorn.

## Known Limitations

- Production-level rate limiting is not implemented.
- Comprehensive penetration and load testing have not been performed.
- Hidden hiring tests are unavailable.
- Dependency audit results have not been independently confirmed.
- Public backend deployment has not been verified.
- Frontend browser interactions are not covered by the 32 Python tests.
- Pagination and caching could improve scalability.
- Duplicate retention could be improved for conflicting records.

## AI Assistance

ChatGPT was used for debugging, implementation guidance, frontend development, security testing, deployment configuration and documentation.

Code changes and local testing were performed using VS Code.

## Disclaimer

Pehla Kadam is a fictional company. All 325 job posts are fictional and are provided exclusively for the BEEP Engineering Hiring Task.
