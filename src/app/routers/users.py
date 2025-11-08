from  fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..crud.session import get_db
from ..schemas.user import UserPublic
from ..models.user import User

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/{user_id}", response_model=UserPublic)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
):
    """Get a user by the `user_id` or status code 404 if not found"""
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Not Found")
    
    return user