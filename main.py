from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Transport API", description="API для управления перевозочными документами", version="1.0.0")

class TransportDocument(BaseModel):
    id: int
    client_name: str
    cargo_type: str
    route: str

db: List[TransportDocument] = [
    TransportDocument(id=1, client_name="ООО Ромашка", cargo_type="Уголь", route="Гомель-Минск"),
    TransportDocument(id=2, client_name="ИП Иванов", cargo_type="Песок", route="Гомель-Брест"),
]

@app.get("/api/v1/documents/", response_model=List[TransportDocument], status_code=status.HTTP_200_OK)
def get_all_documents():
    return db

@app.get("/api/v1/documents/{doc_id}", response_model=TransportDocument, status_code=status.HTTP_200_OK)
def get_document(doc_id: int):
    for doc in db:
        if doc.id == doc_id:
            return doc
    raise HTTPException(status_code=404, detail="Document not found")

@app.post("/api/v1/documents/", response_model=TransportDocument, status_code=status.HTTP_201_CREATED)
def create_document(doc: TransportDocument):
    db.append(doc)
    return doc

@app.delete("/api/v1/documents/{doc_id}", status_code=status.HTTP_200_OK)
def delete_document(doc_id: int):
    global db
    initial_len = len(db)
    db = [doc for doc in db if doc.id != doc_id]
    if len(db) == initial_len:
        raise HTTPException(status_code=404, detail="Document not found")
    return {"message": "Document deleted"}