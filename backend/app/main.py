from fastapi import FastAPI
from .routers import auth, videos, health

app = FastAPI(title="yt-manager API")

app.include_router(health.router, prefix="/api/health", tags=["health"])
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(videos.router, prefix="/api/videos", tags=["videos"])
