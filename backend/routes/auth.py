from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPAuthorizationCredentials
from models import (
    UserSignupRequest, UserLoginRequest, SocialLoginRequest,
    AuthResponse, UserResponse, User
)
from auth import (
    get_password_hash, verify_password, create_access_token,
    get_current_user, validate_password_strength, security
)
from database import Database
from datetime import datetime, timedelta
import logging

router = APIRouter(prefix="/auth", tags=["authentication"])
logger = logging.getLogger(__name__)

async def get_db() -> Database:
    """Dependency to get database instance."""
    # This will be set up in the main server file
    pass

@router.post("/signup", response_model=AuthResponse)
async def signup(user_data: UserSignupRequest, db: Database = Depends(get_db)):
    """Register a new user with email and password."""
    try:
        # Check if user already exists
        existing_user = await db.get_user_by_email(user_data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )
        
        # Validate password strength
        if not validate_password_strength(user_data.password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Password must be at least 8 characters with uppercase, lowercase, and number"
            )
        
        # Create new user
        hashed_password = get_password_hash(user_data.password)
        new_user = User(
            email=user_data.email,
            password=hashed_password,
            name=user_data.name
        )
        
        created_user = await db.create_user(new_user)
        
        # Create access token
        token, expires_at = create_access_token({"sub": created_user.id})
        
        # Return response
        user_response = UserResponse(
            id=created_user.id,
            email=created_user.email,
            name=created_user.name,
            provider=created_user.provider,
            avatar_url=created_user.avatar_url,
            created_at=created_user.created_at
        )
        
        logger.info(f"New user registered: {created_user.email}")
        return AuthResponse(user=user_response, token=token, expires_at=expires_at)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Signup error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration failed"
        )

@router.post("/login", response_model=AuthResponse)
async def login(login_data: UserLoginRequest, db: Database = Depends(get_db)):
    """Login user with email and password."""
    try:
        # Get user by email
        user = await db.get_user_by_email(login_data.email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        
        # Verify password
        if not user.password or not verify_password(login_data.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        
        # Create access token
        token, expires_at = create_access_token({"sub": user.id})
        
        # Return response
        user_response = UserResponse(
            id=user.id,
            email=user.email,
            name=user.name,
            provider=user.provider,
            avatar_url=user.avatar_url,
            created_at=user.created_at
        )
        
        logger.info(f"User logged in: {user.email}")
        return AuthResponse(user=user_response, token=token, expires_at=expires_at)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Login failed"
        )

@router.post("/social", response_model=AuthResponse)
async def social_login(social_data: SocialLoginRequest, db: Database = Depends(get_db)):
    """Login or register user with social provider."""
    try:
        # Check if user exists with this provider
        existing_user = await db.get_user_by_provider(
            social_data.provider, 
            social_data.provider_id
        )
        
        if existing_user:
            # User exists, login
            user = existing_user
            logger.info(f"User logged in via {social_data.provider}: {user.email}")
        else:
            # Check if user exists with same email but different provider
            email_user = await db.get_user_by_email(social_data.email)
            if email_user:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"An account with this email already exists. Please login with {email_user.provider}."
                )
            
            # Create new user
            new_user = User(
                email=social_data.email,
                name=social_data.name,
                provider=social_data.provider,
                provider_id=social_data.provider_id,
                avatar_url=social_data.avatar_url
            )
            
            user = await db.create_user(new_user)
            logger.info(f"New user registered via {social_data.provider}: {user.email}")
        
        # Create access token
        token, expires_at = create_access_token({"sub": user.id})
        
        # Return response
        user_response = UserResponse(
            id=user.id,
            email=user.email,
            name=user.name,
            provider=user.provider,
            avatar_url=user.avatar_url,
            created_at=user.created_at
        )
        
        return AuthResponse(user=user_response, token=token, expires_at=expires_at)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Social login error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Social login failed"
        )

@router.get("/me", response_model=UserResponse)
async def get_current_user_profile(current_user: User = Depends(get_current_user)):
    """Get current authenticated user profile."""
    return UserResponse(
        id=current_user.id,
        email=current_user.email,
        name=current_user.name,
        provider=current_user.provider,
        avatar_url=current_user.avatar_url,
        created_at=current_user.created_at
    )

@router.post("/logout")
async def logout(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Database = Depends(get_db)
):
    """Logout user and invalidate session."""
    try:
        token = credentials.credentials
        # In a more sophisticated setup, you would add the token to a blacklist
        # For now, we'll just return success
        return {"message": "Successfully logged out"}
        
    except Exception as e:
        logger.error(f"Logout error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Logout failed"
        )