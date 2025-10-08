from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter()

class VideoCreate(BaseModel):
    title: str
    description: Optional[str] = ""
    tags: Optional[List[str]] = []
    privacy_status: Optional[str] = "private"

# In-memory store for demo - replace with DB models/CRUD
VIDEOS = {}

@router.get("/", tags=["videos"])
async def list_videos():
    return list(VIDEOS.values())

@router.post("/", tags=["videos"])
async def create_video(payload: VideoCreate):
    from uuid import uuid4
    vid = str(uuid4())
    record = {"id": vid, "title": payload.title, "description": payload.description, "tags": payload.tags, "privacy_status": payload.privacy_status, "status": "draft"}
    VIDEOS[vid] = record
    return record

@router.get("/{video_id}")
async def get_video(video_id: str):
    v = VIDEOS.get(video_id)
    if not v:
        raise HTTPException(status_code=404, detail="not found")
    return v

@router.patch("/{video_id}")
async def update_video(video_id: str, payload: VideoCreate):
    v = VIDEOS.get(video_id)
    if not v:
        raise HTTPException(status_code=404, detail="not found")
    v.update({"title": payload.title, "description": payload.description, "tags": payload.tags, "privacy_status": payload.privacy_status})
    return v

@router.post("/{video_id}/upload")
async def upload_video_file(video_id: str, file: UploadFile = File(...)):
    # This endpoint receives an uploaded file from frontend and saves to local /tmp (demo).
    # Production: upload direct to S3 from frontend or use resumable server-side upload to YouTube.
    if video_id not in VIDEOS:
        raise HTTPException(status_code=404, detail="not found")
    path = f"/tmp/{video_id}_{file.filename}"
    with open(path, "wb") as f:
        content = await file.read()
        f.write(content)
    # TODO: enqueue background job to upload to YouTube using saved credentials
    return {"message": "file received", "path": path}

