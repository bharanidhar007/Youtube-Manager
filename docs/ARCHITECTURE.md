# Architecture Notes

- FastAPI backend handles API + OAuth + background queue enqueuing.
- Redis + RQ for background jobs (workers run separately).
- PostgreSQL for persistent storage (SQLAlchemy models in `app/models.py`).
- Frontend is a Vite React app that calls backend endpoints.
- Upload flow (recommended): direct-to-S3 from frontend, then background server-side upload to YouTube to avoid browser timeouts.
