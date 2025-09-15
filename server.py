from fastapi import FastAPI, APIRouter, HTTPException, Depends, UploadFile, File, Form
from fastapi.responses import FileResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
import random

# Import our modules
from models import *
from database import database
from auth import get_current_user, require_auth
from file_utils import save_uploaded_file, get_file_size_string

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI(title="StreamFlix Ultra API", description="Because ease is overrated ™")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Authentication Routes
@api_router.post("/auth/register", response_model=UserResponse)
async def register(user_data: UserCreate):
    """Register a new user with retro failures"""
    try:
        user = await database.create_user(
            username=user_data.username,
            email=user_data.email,
            password=user_data.password
        )
        token = database.create_jwt_token(user.id, user.username)
        return UserResponse(success=True, user=user, token=token)
    except Exception as e:
        return UserResponse(success=False, message=str(e))

@api_router.post("/auth/login", response_model=UserResponse)
async def login(user_data: UserLogin):
    """Login user with retro failures"""
    try:
        user = await database.authenticate_user(
            username=user_data.username,
            password=user_data.password
        )
        token = database.create_jwt_token(user.id, user.username)
        return UserResponse(success=True, user=user, token=token)
    except Exception as e:
        return UserResponse(success=False, message=str(e))

# Video Routes
@api_router.get("/videos", response_model=VideosResponse)
async def get_videos():
    """Get all videos with retro delays and failures"""
    try:
        videos = await database.get_all_videos()
        return VideosResponse(videos=videos)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/videos/upload", response_model=VideoResponse)
async def upload_video(
    title: str = Form(...),
    description: str = Form(""),
    file: UploadFile = File(...),
    current_user: User = Depends(require_auth)
):
    """Upload a .FLV video with retro failures"""
    try:
        # Save file
        file_path = await save_uploaded_file(file)
        file_size = get_file_size_string(file_path)
        
        # Create video record
        video = await database.create_video(
            title=title,
            description=description,
            user_id=current_user.id,
            file_path=file_path
        )
        
        # Update file size
        await db.videos.update_one(
            {"id": video.id},
            {"$set": {"file_size": file_size}}
        )
        
        return VideoResponse(
            success=True,
            video_id=video.id,
            message="Video uploaded successfully! It will be processed in 2-3 business days."
        )
    except HTTPException as e:
        return VideoResponse(success=False, message=e.detail)
    except Exception as e:
        return VideoResponse(success=False, message=str(e))

@api_router.get("/videos/{video_id}", response_model=VideoWithComments)
async def get_video(video_id: str):
    """Get video with comments"""
    video = await database.get_video_by_id(video_id)
    if not video:
        raise HTTPException(status_code=404, detail="Video not found in the archives")
    
    comments = await database.get_video_comments(video_id)
    return VideoWithComments(video=video, comments=comments)

@api_router.post("/videos/{video_id}/view")
async def increment_view(video_id: str):
    """Increment video view count"""
    await database.increment_video_views(video_id)
    return {"message": "View counted (probably)"}

# User Stats Routes
@api_router.get("/users/{user_id}/stats", response_model=UserStats)
async def get_user_stats(user_id: str, current_user: User = Depends(require_auth)):
    """Get user statistics"""
    user = await database.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Generate some retro activity
    activities = [
        RecentActivity(activity="App crashed during video playback", timestamp=datetime.utcnow()),
        RecentActivity(activity="Failed to upload video (server error)", timestamp=datetime.utcnow()),
        RecentActivity(activity="Volume control malfunctioned", timestamp=datetime.utcnow()),
        RecentActivity(activity="Successfully watched 3 seconds of video", timestamp=datetime.utcnow()),
    ]
    
    return UserStats(
        videos_uploaded=user.videos_uploaded,
        total_views=user.total_views,
        app_crashes=user.app_crashes,
        recent_activity=activities
    )

# Comments Routes
@api_router.post("/videos/{video_id}/comments")
async def add_comment(
    video_id: str,
    comment_text: str = Form(...),
    current_user: User = Depends(require_auth)
):
    """Add comment to video"""
    comment = await database.add_comment(
        video_id=video_id,
        user_id=current_user.id,
        username=current_user.username,
        comment_text=comment_text
    )
    return {"message": "Comment added", "comment": comment}

# File serving route (for uploaded files)
@api_router.get("/files/{filename}")
async def serve_file(filename: str):
    """Serve uploaded files"""
    file_path = f"/app/backend/uploads/{filename}"
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found (probably deleted itself)")
    return FileResponse(file_path)

# Random error endpoint for fun
@api_router.get("/random-error")
async def random_error():
    """Generate random errors for authentic retro experience"""
    errors = [
        "ERROR 404: Success not found",
        "CRITICAL: Everything is working (this is a problem)",
        "BUFFER OVERFLOW: Too much awesome detected",
        "MEMORY LEAK: Your RAM is now our RAM",
        "FATAL ERROR: User tried to be productive"
    ]
    raise HTTPException(status_code=500, detail=random.choice(errors))

# Original hello world endpoint
@api_router.get("/")
async def root():
    return {"message": "StreamFlix Ultra API - Because ease is overrated ™"}

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("startup")
async def startup_event():
    """Seed database on startup"""
    try:
        from seed_data import seed_database
        await seed_database()
        logger.info("🎬 StreamFlix Ultra API started successfully!")
    except Exception as e:
        logger.error(f"Failed to seed database: {e}")

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
