from pydantic import BaseModel

class DocumentUpdate(BaseModel):
    title: str
    link: str
    category: str

class DocumentResponse(DocumentUpdate):
    id: int