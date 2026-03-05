from pydantic import BaseModel, EmailStr
from typing import Optional, Dict, Any
from uuid import UUID
from datetime import datetime

# Authentication Schemas
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    tenant_id: UUID

class UserLogin(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    user_id: UUID
    tenant_id: UUID

class User(BaseModel):
    id: UUID
    username: str
    email: str
    is_active: bool
    is_admin: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# Tenant Schemas
class TenantCreate(BaseModel):
    name: str

class TenantResponse(BaseModel):
    id: UUID
    name: str
    api_key: str
    created_at: datetime
    is_active: bool
    
    class Config:
        from_attributes = True

# Dataset Schemas
class DatasetCreate(BaseModel):
    filename: str
    num_rows: int
    num_columns: int
    task_type: str
    profile: Dict[str, Any]

class DatasetResponse(BaseModel):
    id: UUID
    tenant_id: UUID
    filename: str
    num_rows: int
    num_columns: int
    task_type: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Experiment Schemas
class ExperimentCreate(BaseModel):
    dataset_id: UUID
    model_name: str
    accuracy: float
    f1_score: float
    hyperparameters: Optional[Dict[str, Any]] = None

class ExperimentResponse(BaseModel):
    id: UUID
    tenant_id: UUID
    dataset_id: UUID
    model_name: str
    accuracy: float
    f1_score: float
    hyperparameters: Optional[Dict]
    created_at: datetime
    
    class Config:
        from_attributes = True

# Optimization Run Schemas
class OptimizationRunRequest(BaseModel):
    dataset_id: UUID
    model_name: str
    n_trials: int = 20

class OptimizationRunResponse(BaseModel):
    id: UUID
    experiment_id: UUID
    best_params: Dict[str, Any]
    best_score: float
    n_trials: int
    created_at: datetime
    
    class Config:
        from_attributes = True
