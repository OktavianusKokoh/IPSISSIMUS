from fastapi import APIRouter, HTTPException, Depends, status
from typing import List
from models import (
    AppCreateRequest, AppUpdateRequest, AppResponse, 
    ShowcaseResponse, App, User
)
from auth import get_current_user
from database import Database
import logging

router = APIRouter(prefix="/apps", tags=["apps"])
logger = logging.getLogger(__name__)

async def get_db() -> Database:
    """Dependency to get database instance."""
    pass

@router.get("/", response_model=List[AppResponse])
async def get_user_apps(
    current_user: User = Depends(get_current_user),
    db: Database = Depends(get_db)
):
    """Get all apps for the authenticated user."""
    try:
        apps = await db.get_user_apps(current_user.id)
        return [
            AppResponse(
                id=app.id,
                name=app.name,
                description=app.description,
                category=app.category,
                status=app.status,
                image_url=app.image_url,
                demo_url=app.demo_url,
                github_url=app.github_url,
                is_featured=app.is_featured,
                created_at=app.created_at,
                updated_at=app.updated_at
            )
            for app in apps
        ]
    except Exception as e:
        logger.error(f"Get user apps error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch apps"
        )

@router.post("/", response_model=AppResponse)
async def create_app(
    app_data: AppCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Database = Depends(get_db)
):
    """Create a new app for the authenticated user."""
    try:
        new_app = App(
            name=app_data.name,
            description=app_data.description,
            user_id=current_user.id,
            category=app_data.category,
            image_url=app_data.image_url
        )
        
        created_app = await db.create_app(new_app)
        
        logger.info(f"New app created: {created_app.name} by {current_user.email}")
        
        return AppResponse(
            id=created_app.id,
            name=created_app.name,
            description=created_app.description,
            category=created_app.category,
            status=created_app.status,
            image_url=created_app.image_url,
            demo_url=created_app.demo_url,
            github_url=created_app.github_url,
            is_featured=created_app.is_featured,
            created_at=created_app.created_at,
            updated_at=created_app.updated_at
        )
        
    except Exception as e:
        logger.error(f"Create app error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create app"
        )

@router.get("/{app_id}", response_model=AppResponse)
async def get_app(
    app_id: str,
    current_user: User = Depends(get_current_user),
    db: Database = Depends(get_db)
):
    """Get a specific app by ID."""
    try:
        app = await db.get_app_by_id(app_id, current_user.id)
        if not app:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="App not found"
            )
        
        return AppResponse(
            id=app.id,
            name=app.name,
            description=app.description,
            category=app.category,
            status=app.status,
            image_url=app.image_url,
            demo_url=app.demo_url,
            github_url=app.github_url,
            is_featured=app.is_featured,
            created_at=app.created_at,
            updated_at=app.updated_at
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Get app error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch app"
        )

@router.put("/{app_id}", response_model=AppResponse)
async def update_app(
    app_id: str,
    app_data: AppUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Database = Depends(get_db)
):
    """Update an existing app."""
    try:
        # Check if app exists and belongs to user
        existing_app = await db.get_app_by_id(app_id, current_user.id)
        if not existing_app:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="App not found"
            )
        
        # Prepare update data (only include non-None values)
        update_data = {}
        for field, value in app_data.dict().items():
            if value is not None:
                update_data[field] = value
        
        # Update app
        updated_app = await db.update_app(app_id, current_user.id, update_data)
        if not updated_app:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to update app"
            )
        
        logger.info(f"App updated: {updated_app.name} by {current_user.email}")
        
        return AppResponse(
            id=updated_app.id,
            name=updated_app.name,
            description=updated_app.description,
            category=updated_app.category,
            status=updated_app.status,
            image_url=updated_app.image_url,
            demo_url=updated_app.demo_url,
            github_url=updated_app.github_url,
            is_featured=updated_app.is_featured,
            created_at=updated_app.created_at,
            updated_at=updated_app.updated_at
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Update app error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update app"
        )

@router.delete("/{app_id}")
async def delete_app(
    app_id: str,
    current_user: User = Depends(get_current_user),
    db: Database = Depends(get_db)
):
    """Delete an app."""
    try:
        # Check if app exists and belongs to user
        existing_app = await db.get_app_by_id(app_id, current_user.id)
        if not existing_app:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="App not found"
            )
        
        # Delete app
        success = await db.delete_app(app_id, current_user.id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to delete app"
            )
        
        logger.info(f"App deleted: {existing_app.name} by {current_user.email}")
        return {"message": "App successfully deleted"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Delete app error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete app"
        )

@router.get("/showcase/featured", response_model=List[ShowcaseResponse])
async def get_showcase_apps(db: Database = Depends(get_db)):
    """Get featured apps for the showcase carousel (public endpoint)."""
    try:
        apps = await db.get_featured_apps(limit=10)
        return [
            ShowcaseResponse(
                id=app.id,
                title=app.name,
                description=app.description,
                image=app.image_url or "https://images.unsplash.com/photo-1558655146-d09347e92766?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
                demo_url=app.demo_url
            )
            for app in apps
        ]
    except Exception as e:
        logger.error(f"Get showcase apps error: {str(e)}")
        # Return sample data if database fails
        return [
            ShowcaseResponse(
                id="sample-1",
                title="Vibe Design Studio",
                description="Create beautiful designs with AI-powered tools and templates",
                image="https://images.unsplash.com/photo-1558655146-d09347e92766?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
                demo_url="https://demo.vibedesign.com"
            ),
            ShowcaseResponse(
                id="sample-2",
                title="SmartAnalytics Dashboard", 
                description="Advanced data visualization and business intelligence platform",
                image="https://images.unsplash.com/photo-1551288049-bebda4e38f71?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
                demo_url="https://demo.smartanalytics.com"
            ),
            ShowcaseResponse(
                id="sample-3",
                title="AI Content Generator",
                description="Generate high-quality content with machine learning algorithms", 
                image="https://images.unsplash.com/photo-1677442136019-21780ecad995?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
                demo_url="https://demo.aicontentgen.com"
            ),
            ShowcaseResponse(
                id="sample-4",
                title="E-Commerce Platform",
                description="Complete online store solution with AI-powered recommendations",
                image="https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80", 
                demo_url="https://demo.aicommerce.com"
            ),
            ShowcaseResponse(
                id="sample-5",
                title="Project Management Suite",
                description="Streamline workflows with intelligent task automation",
                image="https://images.unsplash.com/photo-1611224923853-80b023f02d71?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
                demo_url="https://demo.projectai.com"
            )
        ]