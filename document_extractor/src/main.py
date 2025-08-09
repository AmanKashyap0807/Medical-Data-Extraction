from fastapi import FastAPI, UploadFile, File, Form
from src.extractor import extract
import shutil
import os
import uuid

app = FastAPI()

@app.get("/")
def root():
    return {"status": "API is running. Use /extract_from_doc to extract data from documents."}

@app.post("/extract_from_doc")
async def extract_from_doc(
    file: UploadFile = File(...),
    file_format: str = Form(...)
):
    # Save the uploaded file to a temporary location
    temp_filename = f"temp_{uuid.uuid4().hex}_{file.filename}"
    with open(temp_filename, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    try:
        # Call the extract function
        result = extract(temp_filename, file_format)
    finally:
        # Clean up the temp file
        if os.path.exists(temp_filename):
            os.remove(temp_filename)
    return result

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)