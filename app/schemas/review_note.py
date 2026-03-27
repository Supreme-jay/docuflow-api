from pydantic import BaseModel


class ReviewNoteCreate(BaseModel):
    content: str


class ReviewNoteResponse(BaseModel):
    id: int
    document_id: int
    author_id: int
    content: str

    class Config:
        from_attributes = True