from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import uuid

# User Models
class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class User(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    username: str
    email: str
    join_date: datetime = Field(default_factory=datetime.utcnow)
    subscription_type: str = "Basic"
    videos_uploaded: int = 0
    total_views: int = 0
    app_crashes: int = 347  # Default retro number

class UserResponse(BaseModel):
    success: bool
    user: Optional[User] = None
    token: Optional[str] = None
    message: Optional[str] = None

# Video Models
class VideoCreate(BaseModel):
    title: str
    description: str = ""

class Video(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    file_path: str = ""
    thumbnail_path: str = ""
    duration: str = "??:??"
    upload_date: datetime = Field(default_factory=datetime.utcnow)
    views: int = 0
    format: str = "FLV"
    file_size: str = "Unknown"
    description: str = ""
    user_id: str

class VideoResponse(BaseModel):
    success: bool
    video_id: Optional[str] = None
    message: str

class VideosResponse(BaseModel):
    videos: List[Video]

# Comment Models
class Comment(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    video_id: str
    user_id: str
    username: str
    comment: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    likes: int = 0

class VideoWithComments(BaseModel):
    video: Video
    comments: List[Comment]

# Stats Models
class RecentActivity(BaseModel):
    activity: str
    timestamp: datetime

class UserStats(BaseModel):
    videos_uploaded: int
    total_views: int
    app_crashes: int
    recent_activity: List[RecentActivity]