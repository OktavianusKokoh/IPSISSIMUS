# Backend Integration Contracts

## API Contracts

### Authentication Endpoints
- **POST /api/auth/signup** - User registration with email/password
- **POST /api/auth/login** - User login
- **POST /api/auth/social** - Social login (Google, GitHub, Apple)
- **GET /api/auth/me** - Get current user profile
- **POST /api/auth/logout** - User logout

### User Management
- **GET /api/users** - Get user list (admin)
- **PUT /api/users/profile** - Update user profile
- **DELETE /api/users/{id}** - Delete user account

### App Management  
- **GET /api/apps** - Get user's apps
- **POST /api/apps** - Create new app
- **GET /api/apps/{id}** - Get specific app details
- **PUT /api/apps/{id}** - Update app
- **DELETE /api/apps/{id}** - Delete app

### Showcase Management
- **GET /api/showcase** - Get featured apps for carousel

## Mock Data to Replace

### From mock.js:
1. **mockShowcaseData** → Real apps from database
2. **mockUserData** → Real user accounts from database  
3. **mockApps** → Real user-created apps from database

### Frontend Changes Needed:
1. Replace mock alerts with actual API calls
2. Add authentication context/state management
3. Implement real social login flows
4. Add error handling and loading states
5. Replace static carousel with dynamic data from API

## Backend Implementation Plan

### 1. Database Models
```python
# User model
class User:
    - id: ObjectId
    - email: str
    - password: str (hashed)
    - name: str
    - provider: str (email/google/github/apple)
    - provider_id: str
    - created_at: datetime
    - updated_at: datetime

# App model  
class App:
    - id: ObjectId
    - name: str
    - description: str
    - user_id: ObjectId
    - category: str
    - status: str (development/deployed)
    - image_url: str
    - created_at: datetime
    - updated_at: datetime
    - is_featured: bool

# Session model
class Session:
    - id: ObjectId
    - user_id: ObjectId
    - token: str
    - expires_at: datetime
```

### 2. Core Features
- JWT-based authentication
- Password hashing with bcrypt
- Social login integration (OAuth)
- File upload for app images
- User session management
- Input validation and sanitization

### 3. Security Features
- CORS configuration
- Rate limiting
- Input validation with Pydantic
- Secure password requirements
- JWT token expiration

## Frontend & Backend Integration

### 1. Authentication Flow
- Replace mock social login with actual OAuth flows
- Add JWT token storage (localStorage/cookies)
- Implement protected routes
- Add authentication context provider

### 2. API Integration
- Replace mock data calls with axios API calls
- Add loading states during API calls
- Implement proper error handling
- Add toast notifications for success/error states

### 3. State Management
- User authentication state
- App management state  
- Showcase data state
- Form validation states

### 4. Protected Features
- Dashboard for authenticated users
- App creation and management
- Profile management
- Admin panel for showcase management

## Implementation Steps
1. Create database models and connection
2. Implement authentication endpoints
3. Add social login integration
4. Create app management endpoints
5. Update frontend to use real APIs
6. Add error handling and validation
7. Test complete authentication flow
8. Test app creation and management