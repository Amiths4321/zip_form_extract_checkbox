from fastapi import APIRouter
import os
from src.services.checkbox_service import detect_checkbox

router = APIRouter()

@router.get("/extract-checkbox")
def extract_checkbox_api():
    folder = "extracted"
    results = []

    for file in os.listdir(folder):
        if file.endswith((".jpg", ".png")):
            path = os.path.join(folder, file)
            checkbox = detect_checkbox(path)

            results.append({
                "file": file,
                "checkbox": checkbox
            })

    return {"checkbox_results": results}