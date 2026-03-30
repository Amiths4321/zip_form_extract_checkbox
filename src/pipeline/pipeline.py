import os
from src.services.unzip_service import unzip_file
from src.services.ocr_service import extract_text
from src.services.checkbox_service import detect_checkbox
from src.exporters.excel_exporter import export_excel

EXTRACT_DIR = "extracted"

def run_pipeline(zip_path):
    return {"status": "working"}

    folder = unzip_file(zip_path, EXTRACT_DIR)

    results = []

    for file in os.listdir(folder):
        if file.endswith((".jpg", ".png")):
            path = os.path.join(folder, file)

            text = extract_text(path)
            checkbox = detect_checkbox(path)

            results.append({
                "file": file,
                "text": text,
                "checkbox": checkbox
            })

    export_excel(results)

    return results