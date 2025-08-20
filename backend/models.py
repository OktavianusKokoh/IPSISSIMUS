from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List
from datetime import datetime
import uuid
from enum import Enum

class UserProvider(str, Enum):
    EMAIL = "email"
    GOOGLE = "google"
    GITHUB = "github" 
    APPLE = "apple"

class AppStatus(str, Enum):
    DEVELOPMENT = "development"
    DEPLOYED = "deployed"
    PAUSED = "paused"

# Database Models
class User(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: EmailStr
    password: Optional[str] = None
    name: str
    provider: UserProvider = UserProvider.EMAIL
    provider_id: Optional[str] = None
    avatar_url: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class App(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: str
    user_id: str
    category: str
    status: AppStatus = AppStatus.DEVELOPMENT
    image_url: Optional[str] = None
    github_url: Optional[str] = None
    demo_url: Optional[str] = None
    is_featured: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class Session(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    token: str
    expires_at: datetime
    created_at: datetime = Field(default_factory=datetime.utcnow)

# Request Models
class UserSignupRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=100)

class UserLoginRequest(BaseModel):
    email: EmailStr
    password: str

class SocialLoginRequest(BaseModel):
    provider: UserProvider
    provider_id: str
    email: EmailStr
    name: str
    avatar_url: Optional[str] = None

class AppCreateRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: str = Field(..., min_length=10, max_length=500)
    category: str = Field(..., min_length=2, max_length=50)
    image_url: Optional[str] = None

class AppUpdateRequest(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    description: Optional[str] = Field(None, min_length=10, max_length=500)
    category: Optional[str] = Field(None, min_length=2, max_length=50)
    status: Optional[AppStatus] = None
    image_url: Optional[str] = None
    demo_url: Optional[str] = None
    github_url: Optional[str] = None

class UserUpdateRequest(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=50)
    avatar_url: Optional[str] = None

# Response Models
class UserResponse(BaseModel):
    id: str
    email: str
    name: str
    provider: str
    avatar_url: Optional[str] = None
    created_at: datetime

class AppResponse(BaseModel):
    id: str
    name: str
    description: str
    category: str
    status: str
    image_url: Optional[str] = None
    demo_url: Optional[str] = None
    github_url: Optional[str] = None
    is_featured: bool
    created_at: datetime
    updated_at: datetime

class AuthResponse(BaseModel):
    user: UserResponse
    token: str
    expires_at: datetime

class ShowcaseResponse(BaseModel):
    id: str
    title: str
    description: str
    image: str
    demo_url: Optional[str] = None