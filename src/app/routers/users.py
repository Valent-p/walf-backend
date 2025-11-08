from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select # For constructing async queries
from sqlalchemy.orm import Session # Keep for type hinting clarity if needed, but AsyncSession is key

from ..crud.session import get_async_db
from ..schemas.user import UserPublic, UserCreate
from ..models.user import User
from ..utils.security import hash_password

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/register", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
async def register_user( # MARKED ASYNC
    payload: UserCreate,
    db: AsyncSession = Depends(get_async_db)
):
    """Register a new user.
    
    Args:
        payload: The requirements.
        db: The database session.
        
    Returns:
        Newly created user.
    
    Raises:
        HTTPException 400: If email or username is taken.
    """
    username = payload.username.strip().lower()
    email = str(payload.email).strip().lower()
    
    # Check if already exist
    # AWAIT db.execute() and .scalar_one_or_none()
    existing = await db.execute(
        select(User).where((User.username == username) | (User.email == email))
    )
    existing_user = existing.scalar_one_or_none() # Extract the scalar result

    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email or username already taken")
    
    # At this point, the username or email is not taken
    user = User(email=email, username=username, is_active=False, hashed_password=hash_password(payload.password))
    db.add(user)
    
    # AWAIT db.commit() and db.refresh()
    await db.commit()
    await db.refresh(user) # Refresh is often needed after commit to get generated IDs or updated fields
    
    return user

@router.get("/{user_id}", response_model=UserPublic)
async def get_user( # MARKED ASYNC
    user_id: int,
    db: AsyncSession = Depends(get_async_db), # Ensure type hint is AsyncSession
):
    """Get a user by the `user_id` or status code 404 if not found"""
    # AWAIT db.get()
    user = await db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not Found")
    
    return user