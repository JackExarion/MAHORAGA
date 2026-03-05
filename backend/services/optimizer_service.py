from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from sqlalchemy.orm import Session
from uuid import UUID
import pandas as pd

from backend.database import SessionLocal, engine
from backend import models
from backend.services.optuna_optimizer import HyperparameterOptimizer
from backend.services.auth import AuthService
from backend.schemas import OptimizationRunRequest, OptimizationRunResponse

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Optuna Hyperparameter Optimization Service", version="1.0.0")

security = HTTPBearer()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

async def verify_auth(credentials: HTTPAuthCredentials = Depends(security)):
    token_data = AuthService.verify_token(credentials.credentials)
    return token_data

@app.post("/optimize", response_model=OptimizationRunResponse)
async def optimize_hyperparameters(
    request: OptimizationRunRequest,
    token_data: dict = Depends(verify_auth),
    db: Session = Depends(get_db)
):
    """Run hyperparameter optimization for a dataset"""
    
    tenant_id = UUID(token_data.get("tenant_id"))
    
    # Fetch dataset
    dataset = db.query(models.Dataset).filter(
        models.Dataset.id == request.dataset_id,
        models.Dataset.tenant_id == tenant_id
    ).first()
    
    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset not found")
    
    try:
        # In production, load actual data from storage
        # For now, mock data
        import numpy as np
        X = pd.DataFrame(np.random.random((100, 10)))
        y = pd.Series(np.random.randint(0, 2, 100))
        
        # Run optimization
        optimizer = HyperparameterOptimizer(X, y, request.model_name, request.n_trials)
        best_params, best_score = optimizer.optimize()
        
        # Create experiment from optimization
        experiment = models.Experiment(
            tenant_id=tenant_id,
            dataset_id=request.dataset_id,
            model_name=request.model_name,
            accuracy=best_score,
            f1_score=best_score,
            hyperparameters=best_params
        )
        db.add(experiment)
        db.commit()
        
        # Record optimization run
        opt_run = models.OptimizationRun(
            tenant_id=tenant_id,
            experiment_id=experiment.id,
            best_params=best_params,
            best_score=best_score,
            n_trials=request.n_trials
        )
        db.add(opt_run)
        db.commit()
        db.refresh(opt_run)
        
        return OptimizationRunResponse.from_orm(opt_run)
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "optimizer"}
