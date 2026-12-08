# Implementation Notes
- Fixed case-sensitive city alias normalization.
- Fixed experience parsing to return the minimum years.
- Fixed duplicate detection using normalized company, title and city.
- Implemented city, role and fresher search with newest-first sorting.
- Added FastAPI GET /jobs endpoint and input-length validation.
- Added explicit response schema to restrict unintended field exposure.
- Discarded duplicate output records, preserving the original dataset.
- All 32 tests passed; Bandit identified zero security issues.
- Used ChatGPT guidance; implemented and tested locally in VS Code.
