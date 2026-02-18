from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
from typing import Optional

class UserSignup(BaseModel):
    """Model for user signup"""
    username: str = Field(..., min_length=3, max_length=20)
    email: EmailStr
    password: str = Field(..., min_length=6)
    
    class Config:
        json_schema_extra = {
            "example": {
                "username": "john_doe",
                "email": "john@example.com",
                "password": "securepass123"
            }
        }

class UserSignin(BaseModel):
    """Model for user signin"""
    username: str = Field(..., min_length=3, max_length=20)
    password: str = Field(..., min_length=6)
    
    class Config:
        json_schema_extra = {
            "example": {
                "username": "john_doe",
                "password": "securepass123"
            }
        }

class User(BaseModel):
    """User model for validation"""
    username: str = Field(..., min_length=3, max_length=20)
    email: EmailStr
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_seen: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        json_schema_extra = {
            "example": {
                "username": "john_doe",
                "email": "john@example.com",
                "password_hash": "$2b$12$...",
                "created_at": "2026-01-27T10:00:00",
                "last_seen": "2026-01-27T10:30:00"
            }
        }

class UserResponse(BaseModel):
    """User response model (without password)"""
    username: str
    email: str
    created_at: datetime
    
    class Config:
        json_schema_extra = {
            "example": {
                "username": "john_doe",
                "email": "john@example.com",
                "created_at": "2026-01-27T10:00:00"
            }
        }

class Token(BaseModel):
    """JWT Token response"""
    access_token: str
    token_type: str = "bearer"
    username: str
    email: str

class Message(BaseModel):
    """Message model for validation"""
    user_id: str
    username: str
    content: str = Field(..., min_length=1, max_length=1000)
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    recipient_id: Optional[str] = None
    recipient_username: Optional[str] = None
    conversation_id: str = "group"

    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "507f1f77bcf86cd799439011",
                "username": "john_doe",
                "content": "Hello, everyone!",
                "timestamp": "2026-01-27T10:30:15",
                "recipient_id": None,
                "recipient_username": None,
                "conversation_id": "group"
            }
        }

class MessageCreate(BaseModel):
    """Model for creating a new message"""
    message: str = Field(..., min_length=1, max_length=1000)

class UserJoin(BaseModel):
    """Model for user joining with token"""
    token: str