from fastapi import HTTPException, status
from schemas import DocumentUpdate

documents_db = {
    1: {
        "id": 1,
        "title": "Slide Python cơ bản",
        "link": "https://example.com/python-basic",
        "category": "python"
    },
    2: {
        "id": 2,
        "title": "Bài tập HTML CSS",
        "link": "https://example.com/html-css-exercise",
        "category": "frontend"
    }
}

def update_document_service(document_id: int, payload: DocumentUpdate):
    if document_id not in documents_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tài liệu học tập không tồn tại"
        )

    documents_db[document_id].update({
        "title": payload.title,
        "link": payload.link,
        "category": payload.category
    })
    
    return documents_db[document_id]

def delete_document_service(document_id: int):
    if document_id not in documents_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tài liệu học tập không tồn tại"
        )
        
    deleted_document = documents_db.pop(document_id)
    return deleted_document