import os
import uuid
import aiofiles
from typing import Optional
from fastapi import UploadFile, HTTPException
import random

UPLOAD_DIR = "/app/backend/uploads"
ALLOWED_EXTENSIONS = ['.flv']
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB

# Create upload directory if it doesn't exist
os.makedirs(UPLOAD_DIR, exist_ok=True)

async def save_uploaded_file(file: UploadFile) -> str:
    """Save uploaded file with retro validation and failures"""
    
    # Simulate upload failures
    if random.random() < 0.4:  # 40% failure rate
        failure_messages = [
            "UPLOAD FAILED: Server ran out of floppy disks",
            "ERROR: File too advanced for our systems",
            "UPLOAD CANCELLED: Hamster wheel stopped spinning",
            "FAILURE: Upload servers are on lunch break",
            "ERROR: File upload.exe has encountered a problem"
        ]
        raise HTTPException(status_code=500, detail=random.choice(failure_messages))
    
    # Validate file extension
    if not file.filename:
        raise HTTPException(status_code=400, detail="No filename provided")
    
    file_extension = os.path.splitext(file.filename)[1].lower()
    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400, 
            detail=f"ERROR: Only .FLV files allowed! This is 2003, not the future! Got: {file_extension}"
        )
    
    # Read file content to check size
    content = await file.read()
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="ERROR: File too large! Our servers are running on hamster wheels."
        )
    
    # Generate unique filename
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)
    
    # Save file
    async with aiofiles.open(file_path, 'wb') as f:
        await f.write(content)
    
    return file_path

def get_file_size_string(file_path: str) -> str:
    """Get human readable file size"""
    try:
        size_bytes = os.path.getsize(file_path)
        size_mb = size_bytes / (1024 * 1024)
        if size_mb < 1:
            return f"{size_bytes // 1024} KB"
        else:
            return f"{size_mb:.1f} MB"
    except:
        return "Unknown"

def file_exists(file_path: str) -> bool:
    """Check if file exists"""
    return os.path.exists(file_path)