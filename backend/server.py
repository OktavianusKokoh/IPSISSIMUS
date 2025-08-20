from fastapi import FastAPI, APIRouter, Depends
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
from pathlib import Path
import os
import logging

# Import our modules
from database import Database
from routes import auth, apps

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db_instance = Database(client)

# Create the main app
app = FastAPI(title="Emergent Clone API", version="1.0.0")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Dependency to get database instance
async def get_database() -> Database:
    return db_instance

# Override the get_db dependency in route modules
auth.get_db = get_database
apps.get_db = get_database

# Update auth dependency to include database
from auth import get_current_user as _get_current_user
async def get_current_user_with_db(credentials=None, db: Database = Depends(get_database)):
    from auth import verify_token
    from fastapi.security import HTTPBearer
    from fastapi import HTTPException, status
    
    if credentials is None:
        security = HTTPBearer()
        # This will be handled by FastAPI dependency injection
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization required"
        )
    
    token = credentials.credentials
    user = await verify_token(token, db.client)
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user

# Add basic routes
@api_router.get("/")
async def root():
    return {"message": "Emergent Clone API is running", "version": "1.0.0"}

@api_router.get("/health")
async def health_check():
    return {"status": "healthy", "database": "connected"}

# Include route modules
api_router.include_router(auth.router)
api_router.include_router(apps.router)

# Include the main router
app.include_router(api_router)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("startup")
async def startup_event():
    """Initialize database with sample data."""
    try:
        await db_instance.init_sample_data()
        logger.info("✅ Application startup complete")
    except Exception as e:
        logger.error(f"❌ Startup error: {str(e)}")

@app.on_event("shutdown")
async def shutdown_db_client():
    """Close database connections."""
    client.close()
    logger.info("✅ Database connections closed")

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
