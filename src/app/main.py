from fastapi import FastAPI, UploadFile, File, HTTPException
import os
from src.pipeline.pipeline import run_pipeline   
from src.app.routes.upload import router as upload_router
from src.app.routes.extract_text import router as text_router
from src.app.routes.extract_checkbox import router as checkbox_router
app = FastAPI()



app = FastAPI()

app.include_router(upload_router)
app.include_router(text_router)
app.include_router(checkbox_router)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload")
async def upload_zip(file: UploadFile = File(...)):
    
    if not file.filename.endswith(".zip"):
        raise HTTPException(status_code=400, detail="Only ZIP files allowed")

    zip_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(zip_path, "wb") as f:
        f.write(await file.read())

    result = run_pipeline(zip_path)

    return {"result": result}