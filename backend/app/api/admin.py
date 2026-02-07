from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.database import User, Conversation, Message, UsageStats
from app.core.database import get_db
from app.core.security import get_current_user
from typing import List
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

def check_admin(current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """Verify user is admin"""
    user = db.query(User).filter(User.id == current_user['user_id']).first()
    if not user or not user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    return user

@router.get("/stats")
async def get_system_stats(
    admin: User = Depends(check_admin),
    db: Session = Depends(get_db)
):
    """
    Get system-wide statistics
    """
    total_users = db.query(func.count(User.id)).scalar()
    total_conversations = db.query(func.count(Conversation.id)).scalar()
    total_messages = db.query(func.count(Message.id)).scalar()
    
    active_users = db.query(func.count(User.id)).filter(User.is_active == True).scalar()
    
    return {
        "total_users": total_users,
        "active_users": active_users,
        "total_conversations": total_conversations,
        "total_messages": total_messages
    }

@router.get("/users")
async def list_all_users(
    admin: User = Depends(check_admin),
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100
):
    """
    List all users (admin only)
    """
    users = db.query(User).offset(skip).limit(limit).all()
    return users

@router.patch("/users/{user_id}/toggle-active")
async def toggle_user_active(
    user_id: int,
    admin: User = Depends(check_admin),
    db: Session = Depends(get_db)
):
    """
    Toggle user active status
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    user.is_active = not user.is_active
    db.commit()
    
    return {"message": f"User {'activated' if user.is_active else 'deactivated'} successfully"}
