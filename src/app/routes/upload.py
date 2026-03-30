from fastapi import APIRouter, UploadFile, File, HTTPException
import os
from src.pipeline.pipeline import run_pipeline
from src.validators.file_validator import validate_zip

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_zip(file: UploadFile = File(...)):

    validate_zip(file)

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    result = run_pipeline(file_path)

    return {"result": result}