import pytest
from fastapi.testclient import TestClient
from jobfeed.api import app
from jobfeed.feed import load, search

client = TestClient(app)


def test_home():
    assert client.get("/").status_code == 200


def test_job_search():
    response = client.get(
        "/jobs", params={"city": "Pune", "q": "analyst"}
    )
    assert response.status_code == 200
    assert response.json()

    for job in response.json():
        assert job["city"] == "Pune"
        assert "analyst" in job["title"].lower()


@pytest.mark.parametrize("payload", [
    "' OR 1=1 --",
    "'; DROP TABLE jobs; --",
    "' UNION SELECT * FROM users --",
    "<script>alert(1)</script>",
    "../../etc/passwd",
    "../../.env",
    "%00",
    "${7*7}",
])
@pytest.mark.parametrize("parameter", ["city", "q"])
def test_malicious_input(payload, parameter):
    response = client.get(
        "/jobs", params={parameter: payload}
    )
    assert response.status_code in (200, 400, 422)

    if response.status_code == 200:
        assert response.json() == []


def test_invalid_boolean():
    response = client.get(
        "/jobs", params={"fresher_only": "invalid"}
    )
    assert response.status_code == 422


@pytest.mark.parametrize("method", [
    "POST", "PUT", "DELETE", "PATCH"
])
def test_unauthorized_methods(method):
    response = client.request(method, "/jobs")
    assert response.status_code == 405


def test_sensitive_data_exposure():
    response = client.get(
        "/jobs", params={"fresher_only": False}
    )
    assert response.status_code == 200

    allowed = {
        "id", "title", "company", "city",
        "experience", "posted_on", "url"
    }

    for job in response.json():
        assert set(job.keys()) <= allowed


def test_empty_dataset():
    assert search([]) == []


def test_case_insensitive_search():
    assert search(load(), city="PUNE") == search(
        load(), city="pune"
    )


def test_sorting():
    results = search(load())
    dates = [job["posted_on"] for job in results]
    assert dates == sorted(dates, reverse=True)


def test_no_input_mutation():
    jobs = load()
    import copy
    original = copy.deepcopy(jobs)
    search(jobs)
    assert jobs == original


def test_long_input():
    response = client.get(
        "/jobs", params={"q": "a" * 10000}
    )
    assert response.status_code in (400, 422, 414)
