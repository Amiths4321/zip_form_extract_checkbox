from fastapi import UploadFile, HTTPException

def validate_zip(file: UploadFile):
    if not file.filename.endswith(".zip"):
        raise HTTPException(status_code=400, detail="Only ZIP allowed")