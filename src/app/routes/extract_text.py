from fastapi import APIRouter
import os
from src.services.ocr_service import extract_text

router = APIRouter()

@router.get("/extract-text")
def extract_text_api():
    folder = "extracted"
    results = []

    for file in os.listdir(folder):
        if file.endswith((".jpg", ".png")):
            path = os.path.join(folder, file)
            text = extract_text(path)

            results.append({
                "file": file,
                "text": text
            })

    return {"text_results": results}