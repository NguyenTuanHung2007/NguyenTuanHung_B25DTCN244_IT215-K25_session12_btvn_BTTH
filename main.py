from fastapi import FastAPI
import schemas
import user_service

app = FastAPI()

@app.put("/documents/{document_id}")
def update_document(document_id: int, payload: schemas.DocumentUpdate):
    updated_data = user_service.update_document_service(document_id, payload)
    
    return {
        "message": "Cập nhật tài liệu học tập thành công",
        "data": updated_data
    }

@app.delete("/documents/{document_id}")
def delete_document(document_id: int):
    deleted_data = user_service.delete_document_service(document_id)
    
    return {
        "message": "Xóa tài liệu học tập thành công",
        "data": deleted_data
    }