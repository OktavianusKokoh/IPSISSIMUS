from motor.motor_asyncio import AsyncIOMotorClient
from typing import Optional, List
from models import User, App, Session
from datetime import datetime
import os

class Database:
    def __init__(self, client: AsyncIOMotorClient):
        self.client = client
        self.db = client[os.environ['DB_NAME']]
        self.users = self.db.users
        self.apps = self.db.apps
        self.sessions = self.db.sessions

    # User operations
    async def create_user(self, user: User) -> User:
        """Create a new user."""
        result = await self.users.insert_one(user.dict())
        return user

    async def get_user_by_email(self, email: str) -> Optional[User]:
        """Get user by email."""
        user_doc = await self.users.find_one({"email": email})
        return User(**user_doc) if user_doc else None

    async def get_user_by_id(self, user_id: str) -> Optional[User]:
        """Get user by ID."""
        user_doc = await self.users.find_one({"id": user_id})
        return User(**user_doc) if user_doc else None

    async def get_user_by_provider(self, provider: str, provider_id: str) -> Optional[User]:
        """Get user by social provider and ID."""
        user_doc = await self.users.find_one({"provider": provider, "provider_id": provider_id})
        return User(**user_doc) if user_doc else None

    async def update_user(self, user_id: str, update_data: dict) -> Optional[User]:
        """Update user information."""
        update_data["updated_at"] = datetime.utcnow()
        result = await self.users.update_one(
            {"id": user_id}, 
            {"$set": update_data}
        )
        if result.modified_count:
            return await self.get_user_by_id(user_id)
        return None

    async def delete_user(self, user_id: str) -> bool:
        """Delete user and all associated data."""
        # Delete user's apps first
        await self.apps.delete_many({"user_id": user_id})
        # Delete user's sessions
        await self.sessions.delete_many({"user_id": user_id})
        # Delete user
        result = await self.users.delete_one({"id": user_id})
        return result.deleted_count > 0

    # App operations
    async def create_app(self, app: App) -> App:
        """Create a new app."""
        result = await self.apps.insert_one(app.dict())
        return app

    async def get_user_apps(self, user_id: str) -> List[App]:
        """Get all apps for a user."""
        apps_cursor = self.apps.find({"user_id": user_id}).sort("created_at", -1)
        apps = []
        async for app_doc in apps_cursor:
            apps.append(App(**app_doc))
        return apps

    async def get_app_by_id(self, app_id: str, user_id: Optional[str] = None) -> Optional[App]:
        """Get app by ID, optionally filtered by user."""
        query = {"id": app_id}
        if user_id:
            query["user_id"] = user_id
        
        app_doc = await self.apps.find_one(query)
        return App(**app_doc) if app_doc else None

    async def update_app(self, app_id: str, user_id: str, update_data: dict) -> Optional[App]:
        """Update app information."""
        update_data["updated_at"] = datetime.utcnow()
        result = await self.apps.update_one(
            {"id": app_id, "user_id": user_id},
            {"$set": update_data}
        )
        if result.modified_count:
            return await self.get_app_by_id(app_id, user_id)
        return None

    async def delete_app(self, app_id: str, user_id: str) -> bool:
        """Delete an app."""
        result = await self.apps.delete_one({"id": app_id, "user_id": user_id})
        return result.deleted_count > 0

    async def get_featured_apps(self, limit: int = 10) -> List[App]:
        """Get featured apps for showcase."""
        apps_cursor = self.apps.find({"is_featured": True}).sort("updated_at", -1).limit(limit)
        apps = []
        async for app_doc in apps_cursor:
            apps.append(App(**app_doc))
        return apps

    async def set_app_featured(self, app_id: str, is_featured: bool) -> bool:
        """Set app as featured or not."""
        result = await self.apps.update_one(
            {"id": app_id},
            {"$set": {"is_featured": is_featured, "updated_at": datetime.utcnow()}}
        )
        return result.modified_count > 0

    # Session operations
    async def create_session(self, session: Session) -> Session:
        """Create a new session."""
        await self.sessions.insert_one(session.dict())
        return session

    async def get_session(self, token: str) -> Optional[Session]:
        """Get session by token."""
        session_doc = await self.sessions.find_one({"token": token})
        return Session(**session_doc) if session_doc else None

    async def delete_session(self, token: str) -> bool:
        """Delete a session."""
        result = await self.sessions.delete_one({"token": token})
        return result.deleted_count > 0

    async def delete_user_sessions(self, user_id: str) -> bool:
        """Delete all sessions for a user."""
        result = await self.sessions.delete_many({"user_id": user_id})
        return result.deleted_count > 0

    async def cleanup_expired_sessions(self) -> int:
        """Remove expired sessions."""
        result = await self.sessions.delete_many({"expires_at": {"$lt": datetime.utcnow()}})
        return result.deleted_count

    # Initialize database with sample data
    async def init_sample_data(self):
        """Initialize database with sample showcase data."""
        sample_apps = [
            {
                "id": "sample-1",
                "name": "Vibe Design Studio",
                "description": "Create beautiful designs with AI-powered tools and templates",
                "user_id": "system",
                "category": "Design",
                "status": "deployed",
                "image_url": "https://images.unsplash.com/photo-1558655146-d09347e92766?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
                "demo_url": "https://demo.vibedesign.com",
                "is_featured": True,
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "id": "sample-2", 
                "name": "SmartAnalytics Dashboard",
                "description": "Advanced data visualization and business intelligence platform",
                "user_id": "system",
                "category": "Analytics",
                "status": "deployed",
                "image_url": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
                "demo_url": "https://demo.smartanalytics.com",
                "is_featured": True,
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "id": "sample-3",
                "name": "AI Content Generator",
                "description": "Generate high-quality content with machine learning algorithms",
                "user_id": "system", 
                "category": "AI/ML",
                "status": "deployed",
                "image_url": "https://images.unsplash.com/photo-1677442136019-21780ecad995?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
                "demo_url": "https://demo.aicontentgen.com",
                "is_featured": True,
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "id": "sample-4",
                "name": "E-Commerce Platform",
                "description": "Complete online store solution with AI-powered recommendations",
                "user_id": "system",
                "category": "E-commerce", 
                "status": "deployed",
                "image_url": "https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
                "demo_url": "https://demo.aicommerce.com",
                "is_featured": True,
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            },
            {
                "id": "sample-5",
                "name": "Project Management Suite",
                "description": "Streamline workflows with intelligent task automation",
                "user_id": "system",
                "category": "Productivity",
                "status": "deployed", 
                "image_url": "https://images.unsplash.com/photo-1611224923853-80b023f02d71?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
                "demo_url": "https://demo.projectai.com",
                "is_featured": True,
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            }
        ]

        # Check if sample data already exists
        existing_count = await self.apps.count_documents({"user_id": "system", "is_featured": True})
        if existing_count == 0:
            await self.apps.insert_many(sample_apps)
            print("✅ Sample showcase data initialized")
        else:
            print("✅ Sample showcase data already exists")