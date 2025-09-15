from fastapi import HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from database import database
from models import User
from typing import Optional

security = HTTPBearer(auto_error=False)

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> Optional[User]:
    """Get current user from JWT token"""
    if not credentials:
        return None
    
    try:
        payload = database.verify_jwt_token(credentials.credentials)
        if not payload:
            return None
        
        user = await database.get_user_by_id(payload['user_id'])
        return user
    except Exception:
        return None

async def require_auth(current_user: User = Depends(get_current_user)) -> User:
    """Require authentication for protected routes"""
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required (like it's 2003!)"
        )
    return current_user