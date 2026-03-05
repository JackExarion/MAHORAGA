from fastapi import FastAPI, UploadFile, File
from sqlalchemy.orm import Session
import shutil
import os

from backend.database import SessionLocal
from backend.models import Dataset, Experiment
from backend.services.profiler import profile_dataset
from backend.services.strategy import select_model
from backend.services.trainer import train_model

app = FastAPI()

UPLOAD_FOLDER = "backend/uploads"

# ensure uploads directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    
    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    profile = profile_dataset(filepath)
    model_name = select_model(profile)
    accuracy, f1 = train_model(filepath, model_name)
    
    db: Session = SessionLocal()
    
    dataset = Dataset(
        filename=file.filename,
        num_rows=profile["rows"],
        # models.Dataset defines column num_columns not num_cols
        num_columns=profile["cols"],
        task_type=profile["task_type"],
        profile=profile
        )
    
    try:
        db.add(dataset)
        db.commit()
        db.refresh(dataset)
        
        experiment = Experiment(
            dataset_id=dataset.id,
            model_name=model_name,
            accuracy=accuracy,
            f1_score=f1
            )
        db.add(experiment)
        db.commit()
    finally:
        db.close()
    
    return {"profile": profile,
            "model_used": model_name,
            "accuracy": accuracy,
            "f1_score": f1
            }