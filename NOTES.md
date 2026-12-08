# Implementation Notes
- Fixed case-sensitive city alias normalization.
- Fixed experience parsing to return the lowest number.
- Fixed duplicate detection using normalized company, title and city.
- Added case-insensitive city and role search with fresher filtering.
- Added newest-first sorting and a FastAPI GET /jobs endpoint.
- Discarded duplicate records from the results, not the original dataset.
- All three original tests passed without modifying the tests.
- Tested the required Pune analyst API endpoint locally.
- Used ChatGPT for debugging and implementation guidance.