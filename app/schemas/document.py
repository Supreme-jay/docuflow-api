from pydantic import BaseModel
from typing import Optional, Literal


class DocumentCreate(BaseModel):
    title: str
    file_name: str
    file_type: str


class DocumentUpdateStatus(BaseModel):
    status: Literal["uploaded", "under_review", "approved", "rejected"]


class DocumentResponse(BaseModel):
    id: int
    title: str
    file_name: str
    file_type: str
    document_type: str
    extracted_data: Optional[str] = None
    summary: Optional[str] = None
    status: str
    uploaded_by: int

    class Config:
        from_attributes = True