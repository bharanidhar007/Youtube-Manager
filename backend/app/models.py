from sqlalchemy import Column, String, DateTime, Enum, JSON, Integer, ForeignKey, Table, Boolean
from sqlalchemy.dialects.postgresql import UUID, JSONB, ARRAY
from sqlalchemy.ext.declarative import declarative_base
import enum, uuid, datetime

Base = declarative_base()

class VideoStatus(enum.Enum):
    draft = "draft"
    scheduled = "scheduled"
    uploaded = "uploaded"
    published = "published"
    deleted = "deleted"

class User(Base):
    __tablename__ = 'users'
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, nullable=False)
    name = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class ConnectedChannel(Base):
    __tablename__ = 'connected_channels'
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey('users.id'))
    google_account_id = Column(String)
    channel_id = Column(String)
    access_token = Column(String)
    refresh_token = Column(String)
    token_expiry = Column(DateTime)
    scopes = Column(ARRAY(String))

class Video(Base):
    __tablename__ = 'videos'
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    channel_id = Column(UUID(as_uuid=True), ForeignKey('connected_channels.id'))
    youtube_video_id = Column(String, nullable=True)
    title = Column(String)
    description = Column(String)
    tags = Column(ARRAY(String))
    privacy_status = Column(String)
    scheduled_publish_time = Column(DateTime, nullable=True)
    status = Column(Enum(VideoStatus), default=VideoStatus.draft)
    metadata = Column(JSONB)
