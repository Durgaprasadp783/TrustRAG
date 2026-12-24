import json
import os
from datetime import datetime

def save_chunks(chunks, filename):
    os.makedirs("extracted", exist_ok=True)

    path = "extracted/chunks.json"

    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = []

    doc_id = os.path.splitext(filename)[0]
    start = len(data) + 1

    for i, chunk in enumerate(chunks):
        data.append({
            "document_id": doc_id,
            "chunk_id": start + i,
            "filename": filename,
            "created_at": datetime.now().isoformat(),
            "text": chunk
        })

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print("Document metadata saved successfully!")