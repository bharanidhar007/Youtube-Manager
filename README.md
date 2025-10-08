# yt-manager (scaffold)

This repository is a scaffold for a YouTube video management tool:
- Backend: FastAPI (Python)
- Frontend: React (Vite)
- Database: PostgreSQL (SQLAlchemy + Alembic)
- Background worker: RQ (Redis) / Celery placeholder
- Storage: S3-compatible (placeholder)
- OAuth: Google OAuth skeleton for YouTube Data API v3

This scaffold includes example endpoints for OAuth, video list, video metadata CRUD, upload placeholders, scheduling job skeleton, and deployment infra (docker-compose).

**What I generated:** basic files to get started. You'll need to fill in credentials, implement production error handling, and extend features as required.

## Quick dev notes (local)
1. Copy `.env.example` to `.env` and set values.
2. Build & run with Docker Compose (local): `docker-compose up --build`
3. Backend: FastAPI at `http://localhost:8000` (docs at `/docs`)
4. Frontend: React Vite at `http://localhost:3000`

I included a zipped copy of the scaffold in `/mnt/data/yt-manager.zip`.

