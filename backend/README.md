# Backend (FastAPI) - yt-manager

This folder contains a minimal FastAPI app skeleton.

Key endpoints:
- `GET /api/health/ping` - health check
- `GET /api/auth/login` - redirect to Google OAuth (skeleton)
- `GET /api/auth/callback` - OAuth callback (skeleton)
- `GET /api/videos` - list demo videos (in-memory)
- `POST /api/videos` - create demo video
- `POST /api/videos/{id}/upload` - upload file (saved to /tmp for demo)

Extend these with your database and real YouTube integration.
