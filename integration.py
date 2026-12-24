import json

def get_chunks():
    with open("extracted/chunks.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    result = []

    for item in data:
        result.append({
            "document_id": item.get("document_id", item.get("filename")),
            "chunk_id": item["chunk_id"],
            "text": item["text"]
        })

    return result

if __name__ == "__main__":
    chunks = get_chunks()
    print("Total chunks:", len(chunks))

    for item in chunks[:3]:
        print(item)