from pydantic import BaseModel


class DocumentAnalyticsResponse(BaseModel):
    total_documents: int
    uploaded_documents: int
    under_review_documents: int
    approved_documents: int
    rejected_documents: int