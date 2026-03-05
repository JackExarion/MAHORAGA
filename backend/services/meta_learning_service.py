from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from sqlalchemy.orm import Session
from uuid import UUID
from pydantic import BaseModel
from typing import Optional, Dict, Any
import pandas as pd

from backend.database import SessionLocal, engine
from backend import models
from backend.services.meta_learning import SimilarityBasedMetaLearning
from backend.services.auth import AuthService

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Meta-Learning Similarity Service", version="1.0.0")

security = HTTPBearer()

# Global meta learning instance
meta_learner = SimilarityBasedMetaLearning()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

async def verify_auth(credentials: HTTPAuthCredentials = Depends(security)):
    token_data = AuthService.verify_token(credentials.credentials)
    return token_data

class SimilarTaskRequest(BaseModel):
    dataset_id: UUID
    k: int = 5

class SimilarTaskResponse(BaseModel):
    task_id: str
    model_name: str
    similarity_score: float
    metrics: Dict[str, Any]

class ModelSuggestionResponse(BaseModel):
    recommended_model: str
    confidence: float
    similar_tasks_count: int

@app.post("/find-similar-tasks", response_model=list[SimilarTaskResponse])
async def find_similar_tasks(
    request: SimilarTaskRequest,
    token_data: dict = Depends(verify_auth),
    db: Session = Depends(get_db)
):
    """Find similar tasks based on dataset characteristics"""
    
    tenant_id = UUID(token_data.get("tenant_id"))
    
    # Fetch dataset
    dataset = db.query(models.Dataset).filter(
        models.Dataset.id == request.dataset_id,
        models.Dataset.tenant_id == tenant_id
    ).first()
    
    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset not found")
    
    try:
        # Load dataset profile and convert to DataFrame
        profile = dataset.profile
        
        # Mock data for demonstration
        X = pd.DataFrame()
        y = pd.Series()
        
        # Find similar tasks
        similar_tasks = meta_learner.find_similar_tasks(X, y, k=request.k)
        
        return [
            SimilarTaskResponse(
                task_id=task['task_id'],
                model_name=task['model_name'],
                similarity_score=task['similarity_score'],
                metrics=task['metrics']
            )
            for task in similar_tasks
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/suggest-model")
async def suggest_model(
    request: SimilarTaskRequest,
    token_data: dict = Depends(verify_auth),
    db: Session = Depends(get_db)
) -> ModelSuggestionResponse:
    """Get model and hyperparameter suggestions based on similar tasks"""
    
    tenant_id = UUID(token_data.get("tenant_id"))
    
    # Fetch dataset
    dataset = db.query(models.Dataset).filter(
        models.Dataset.id == request.dataset_id,
        models.Dataset.tenant_id == tenant_id
    ).first()
    
    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset not found")
    
    try:
        # Mock data
        X = pd.DataFrame()
        y = pd.Series()
        
        # Get suggestions
        model_name, params = meta_learner.suggest_model_and_params(X, y)
        
        similar_tasks = meta_learner.find_similar_tasks(X, y, k=request.k)
        
        return ModelSuggestionResponse(
            recommended_model=model_name,
            confidence=0.85 if similar_tasks else 0.5,
            similar_tasks_count=len(similar_tasks)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/register-task")
async def register_task(
    experiment_id: UUID,
    token_data: dict = Depends(verify_auth),
    db: Session = Depends(get_db)
):
    """Register a completed experiment for meta-learning"""
    
    tenant_id = UUID(token_data.get("tenant_id"))
    
    experiment = db.query(models.Experiment).filter(
        models.Experiment.id == experiment_id,
        models.Experiment.tenant_id == tenant_id
    ).first()
    
    if not experiment:
        raise HTTPException(status_code=404, detail="Experiment not found")
    
    try:
        # Register in meta-learner
        meta_learner.register_task(
            task_id=str(experiment.id),
            X=pd.DataFrame(),  # Mock
            y=pd.Series(),     # Mock
            model_name=experiment.model_name,
            performance_metrics={
                'accuracy': float(experiment.accuracy),
                'f1_score': float(experiment.f1_score)
            }
        )
        
        return {"status": "registered", "task_id": str(experiment.id)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "meta-learning"}
