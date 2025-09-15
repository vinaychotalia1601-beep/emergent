from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path
from typing import Optional, List
import bcrypt
import jwt
from datetime import datetime, timedelta
import random
import asyncio
from models import User, Video, Comment, RecentActivity

# Load environment variables
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Get MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Collections
users_collection = db.users
videos_collection = db.videos
comments_collection = db.comments

# JWT Secret
JWT_SECRET = os.environ.get('JWT_SECRET', 'streamflix_ultra_secret_key_2003')

class Database:
    @staticmethod
    async def simulate_retro_delay():
        """Add random delay to simulate retro experience"""
        await asyncio.sleep(random.uniform(1, 4))
    
    @staticmethod
    def simulate_retro_failure(failure_rate: float = 0.3) -> bool:
        """Simulate random failures for authentic retro experience"""
        return random.random() < failure_rate
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Hash password with bcrypt"""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    @staticmethod
    def verify_password(password: str, hashed: str) -> bool:
        """Verify password against hash"""
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    
    @staticmethod
    def create_jwt_token(user_id: str, username: str) -> str:
        """Create JWT token for user"""
        payload = {
            'user_id': user_id,
            'username': username,
            'exp': datetime.utcnow() + timedelta(days=7)
        }
        return jwt.encode(payload, JWT_SECRET, algorithm='HS256')
    
    @staticmethod
    def verify_jwt_token(token: str) -> Optional[dict]:
        """Verify JWT token and return payload"""
        try:
            payload = jwt.decode(token, JWT_SECRET, algorithms=['HS256'])
            return payload
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None

    # User operations
    async def create_user(self, username: str, email: str, password: str) -> Optional[User]:
        """Create a new user with retro failure simulation"""
        await self.simulate_retro_delay()
        
        # Simulate registration failures
        if self.simulate_retro_failure(0.4):  # 40% failure rate
            failure_messages = [
                'Registration servers crashed (as intended)',
                'Username already exists in parallel universe',
                'Email format not supported in 2003',
                'Registration queue is full (capacity: 1)',
                'ERROR: Success.exe has stopped working'
            ]
            raise Exception(random.choice(failure_messages))
        
        # Check if user already exists
        existing_user = await users_collection.find_one({
            "$or": [{"username": username}, {"email": email}]
        })
        
        if existing_user:
            raise Exception("Username or email already exists in this dimension")
        
        # Create new user
        user = User(
            username=username,
            email=email,
        )
        
        user_dict = user.dict()
        user_dict['password_hash'] = self.hash_password(password)
        user_dict['join_date'] = datetime.utcnow()
        
        await users_collection.insert_one(user_dict)
        return user
    
    async def authenticate_user(self, username: str, password: str) -> Optional[User]:
        """Authenticate user with retro failure simulation"""
        await self.simulate_retro_delay()
        
        # Simulate login failures - reduced rate for better UX
        if self.simulate_retro_failure(0.15):  # 15% failure rate instead of 30%
            failure_messages = [
                'Server is taking a coffee break',
                'Password contains too much happiness',
                'Username conflicts with ancient prophecy',
                'Authentication servers are on dial-up',
                'Error: Success not found'
            ]
            raise Exception(random.choice(failure_messages))
        
        # Find user
        user_doc = await users_collection.find_one({"username": username})
        if not user_doc:
            raise Exception("User not found in the archives")
        
        # Verify password
        if not self.verify_password(password, user_doc['password_hash']):
            raise Exception("Password incorrect (try 'password123')")
        
        # Return user without password hash
        user_doc.pop('password_hash', None)
        user_doc.pop('_id', None)
        return User(**user_doc)
    
    async def get_user_by_id(self, user_id: str) -> Optional[User]:
        """Get user by ID"""
        user_doc = await users_collection.find_one({"id": user_id})
        if user_doc:
            user_doc.pop('password_hash', None)
            user_doc.pop('_id', None)
            return User(**user_doc)
        return None

    # Video operations
    async def create_video(self, title: str, description: str, user_id: str, file_path: str = "") -> Video:
        """Create a new video entry"""
        await self.simulate_retro_delay()
        
        # Simulate upload failures
        if self.simulate_retro_failure(0.4):  # 40% failure rate
            raise Exception("UPLOAD FAILED: Server ran out of floppy disks")
        
        video = Video(
            title=title,
            description=description,
            user_id=user_id,
            file_path=file_path,
            upload_date=datetime.utcnow()
        )
        
        video_dict = video.dict()
        await videos_collection.insert_one(video_dict)
        
        # Update user video count
        await users_collection.update_one(
            {"id": user_id},
            {"$inc": {"videos_uploaded": 1}}
        )
        
        return video
    
    async def get_all_videos(self) -> List[Video]:
        """Get all videos with retro delay"""
        await self.simulate_retro_delay()
        
        # Sometimes fail to load videos
        if self.simulate_retro_failure(0.15):  # 15% failure rate
            raise Exception("Video database is buffering...")
        
        videos_cursor = videos_collection.find({})
        videos = []
        async for video_doc in videos_cursor:
            video_doc.pop('_id', None)
            videos.append(Video(**video_doc))
        
        return videos
    
    async def get_video_by_id(self, video_id: str) -> Optional[Video]:
        """Get video by ID"""
        video_doc = await videos_collection.find_one({"id": video_id})
        if video_doc:
            video_doc.pop('_id', None)
            return Video(**video_doc)
        return None
    
    async def increment_video_views(self, video_id: str):
        """Increment video view count"""
        await videos_collection.update_one(
            {"id": video_id},
            {"$inc": {"views": 1}}
        )
    
    # Comment operations
    async def add_comment(self, video_id: str, user_id: str, username: str, comment_text: str) -> Comment:
        """Add comment to video"""
        comment = Comment(
            video_id=video_id,
            user_id=user_id,
            username=username,
            comment=comment_text
        )
        
        comment_dict = comment.dict()
        await comments_collection.insert_one(comment_dict)
        return comment
    
    async def get_video_comments(self, video_id: str) -> List[Comment]:
        """Get comments for a video"""
        comments_cursor = comments_collection.find({"video_id": video_id}).sort("timestamp", -1)
        comments = []
        async for comment_doc in comments_cursor:
            comment_doc.pop('_id', None)
            comments.append(Comment(**comment_doc))
        return comments

# Initialize database instance
database = Database()