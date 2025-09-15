from database import database, users_collection, videos_collection, comments_collection
from models import User, Video, Comment
from datetime import datetime
import asyncio

async def seed_database():
    """Seed database with sample data for StreamFlix Ultra"""
    
    print("🎬 Seeding StreamFlix Ultra database...")
    
    # Clear existing data
    await users_collection.delete_many({})
    await videos_collection.delete_many({})
    await comments_collection.delete_many({})
    
    # Create sample users
    sample_users = [
        {
            "id": "user_retro_2000",
            "username": "RetroGamer2000",
            "email": "retro@hotmail.com",
            "password_hash": database.hash_password("password123"),
            "join_date": datetime(2001, 4, 1),
            "subscription_type": "Basic",
            "videos_uploaded": 12,
            "total_views": 98765,
            "app_crashes": 347
        },
        {
            "id": "user_dial_up",
            "username": "DialUpWarrior",
            "email": "dialup@aol.com", 
            "password_hash": database.hash_password("internet56k"),
            "join_date": datetime(2002, 8, 15),
            "subscription_type": "Premium",
            "videos_uploaded": 8,
            "total_views": 45234,
            "app_crashes": 892
        },
        {
            "id": "user_cool_kid",
            "username": "xXCoolKid2003Xx",
            "email": "coolkid@yahoo.com",
            "password_hash": database.hash_password("gaming123"),
            "join_date": datetime(2003, 12, 25),
            "subscription_type": "Basic", 
            "videos_uploaded": 3,
            "total_views": 1337,
            "app_crashes": 156
        }
    ]
    
    await users_collection.insert_many(sample_users)
    
    # Create sample videos
    sample_videos = [
        {
            "id": "video_1",
            "title": "Epic Cat Compilation.flv",
            "file_path": "",
            "thumbnail_path": "https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?w=400&h=300&fit=crop",
            "duration": "12:34", 
            "upload_date": datetime(2003, 5, 15),
            "views": 42069,
            "format": "FLV",
            "file_size": "2.3 GB",
            "description": "The ultimate cat compilation from the golden age of internet",
            "user_id": "user_retro_2000"
        },
        {
            "id": "video_2",
            "title": "Dancing Baby Remix.flv",
            "file_path": "",
            "thumbnail_path": "https://images.unsplash.com/photo-1476703993599-0035a21b17a9?w=400&h=300&fit=crop",
            "duration": "5:23",
            "upload_date": datetime(2001, 12, 3),
            "views": 1337,
            "format": "FLV", 
            "file_size": "890 MB",
            "description": "Classic dancing baby but with 2000s dubstep",
            "user_id": "user_dial_up"
        },
        {
            "id": "video_3", 
            "title": "Windows XP Error Sounds ASMR.flv",
            "file_path": "",
            "thumbnail_path": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=400&h=300&fit=crop",
            "duration": "45:12",
            "upload_date": datetime(2004, 8, 21),
            "views": 8888,
            "format": "FLV",
            "file_size": "5.7 GB", 
            "description": "Relaxing compilation of Windows error sounds for maximum nostalgia",
            "user_id": "user_retro_2000"
        },
        {
            "id": "video_4",
            "title": "Dial-up Internet Sounds.flv", 
            "file_path": "",
            "thumbnail_path": "https://images.unsplash.com/photo-1606092195730-5d7b9af1efc5?w=400&h=300&fit=crop",
            "duration": "2:47",
            "upload_date": datetime(2002, 3, 17),
            "views": 56789,
            "format": "FLV",
            "file_size": "1.2 GB",
            "description": "Pure nostalgia: the beautiful sounds of 56k dial-up connection",
            "user_id": "user_dial_up"
        },
        {
            "id": "video_5",
            "title": "Flash Game Speedrun.flv",
            "file_path": "",
            "thumbnail_path": "https://images.unsplash.com/photo-1511512578047-dfb367046420?w=400&h=300&fit=crop", 
            "duration": "18:56",
            "upload_date": datetime(2005, 11, 2),
            "views": 23456,
            "format": "FLV",
            "file_size": "3.4 GB",
            "description": "World record speedrun of that flash game everyone played",
            "user_id": "user_cool_kid"
        }
    ]
    
    await videos_collection.insert_many(sample_videos)
    
    # Create sample comments
    sample_comments = [
        {
            "id": "comment_1",
            "video_id": "video_1", 
            "user_id": "user_cool_kid",
            "username": "xXCoolKid2003Xx",
            "comment": "first!!!111",
            "timestamp": datetime(2003, 5, 15, 14, 23, 1),
            "likes": 42
        },
        {
            "id": "comment_2",
            "video_id": "video_1",
            "user_id": "user_retro_2000", 
            "username": "RetroMaster",
            "comment": "this video changed my life and ruined my computer",
            "timestamp": datetime(2003, 5, 16, 9, 17, 33),
            "likes": 156
        },
        {
            "id": "comment_3",
            "video_id": "video_1",
            "user_id": "user_dial_up",
            "username": "DialUpWarrior", 
            "comment": "took me 6 hours to buffer this but worth it",
            "timestamp": datetime(2003, 5, 20, 22, 45, 12),
            "likes": 89
        }
    ]
    
    await comments_collection.insert_many(sample_comments)
    
    print("✅ Database seeded successfully with retro content!")
    print("📊 Created:")
    print(f"   - {len(sample_users)} users")
    print(f"   - {len(sample_videos)} videos") 
    print(f"   - {len(sample_comments)} comments")

if __name__ == "__main__":
    asyncio.run(seed_database())