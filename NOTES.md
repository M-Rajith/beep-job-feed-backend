# Implementation Notes
- Fixed case-sensitive city normalization and duplicate detection.
- Fixed experience parsing to return the minimum required years.
- Implemented city, role and fresher filtering with newest-first sorting.
- Developed FastAPI REST endpoints with query-length validation.
- Added explicit response schemas to restrict unintended data exposure.
- Built a mobile-first frontend and deployed it on Vercel.
- Discarded duplicate results while preserving the original dataset.
- All 32 automated tests passed; Bandit identified zero security issues.
- Used ChatGPT for development, debugging, testing and deployment guidance.
