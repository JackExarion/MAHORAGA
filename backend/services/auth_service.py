from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from sqlalchemy.orm import Session
from datetime import timedelta
import secrets

from backend.database import SessionLocal, engine
from backend import models
from backend.schemas import UserCreate, UserLogin, TokenResponse, TenantCreate, TenantResponse, User
from backend.services.auth import AuthService, ACCESS_TOKEN_EXPIRE_MINUTES

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Authentication Service", version="1.0.0")

security = HTTPBearer()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/register-tenant", response_model=TenantResponse)
async def register_tenant(
    request: TenantCreate,
    db: Session = Depends(get_db)
):
    """Register a new tenant (multi-tenancy)"""
    
    # Check if tenant already exists
    existing = db.query(models.Tenant).filter(models.Tenant.name == request.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Tenant already exists")
    
    # Generate unique API key
    api_key = secrets.token_urlsafe(32)
    
    tenant = models.Tenant(
        name=request.name,
        api_key=api_key
    )
    db.add(tenant)
    db.commit()
    db.refresh(tenant)
    
    return TenantResponse.from_orm(tenant)

@app.post("/register", response_model=User)
async def register_user(
    request: UserCreate,
    db: Session = Depends(get_db)
):
    """Register a new user"""
    
    # Check if user already exists
    existing = db.query(models.User).filter(
        (models.User.username == request.username) | 
        (models.User.email == request.email)
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="User already exists")
    
    # Verify tenant exists
    tenant = db.query(models.Tenant).filter(models.Tenant.id == request.tenant_id).first()
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")
    
    # Create user
    user = models.User(
        tenant_id=request.tenant_id,
        username=request.username,
        email=request.email,
        hashed_password=AuthService.hash_password(request.password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return User.from_orm(user)

@app.post("/login", response_model=TokenResponse)
async def login(
    request: UserLogin,
    db: Session = Depends(get_db)
):
    """Authenticate user and return JWT token"""
    
    user = db.query(models.User).filter(models.User.username == request.username).first()
    
    if not user or not AuthService.verify_password(request.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive"
        )
    
    # Create JWT token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = AuthService.create_access_token(
        data={"sub": str(user.id), "tenant_id": str(user.tenant_id)},
        expires_delta=access_token_expires
    )
    
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user_id=user.id,
        tenant_id=user.tenant_id
    )

@app.get("/validate-token")
async def validate_token(credentials: HTTPAuthCredentials = Depends(security)):
    """Validate and return token information"""
    try:
        token_data = AuthService.verify_token(credentials.credentials)
        return {
            "valid": True,
            "user_id": token_data.get("user_id"),
            "tenant_id": token_data.get("tenant_id")
        }
    except HTTPException:
        return {"valid": False}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "auth"}
