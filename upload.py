from fastapi import FastAPI, UploadFile, File, HTTPException
import os
import shutil

from extraction import extract_text
from chunking import chunk_text
from storage import save_chunks

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename.lower().endswith((".pdf", ".docx", ".txt")):
        raise HTTPException(400, "Unsupported file format")

    path = os.path.join(UPLOAD_DIR, os.path.basename(file.filename))

    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    text = extract_text(path)
    chunks = chunk_text(text)
    save_chunks(chunks, file.filename)

    return {

        "message": "Document uploaded successfully",
        "filename": file.filename,
        "total_chunks": len(chunks)
    }