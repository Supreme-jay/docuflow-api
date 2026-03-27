from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import require_admin
from app.core.database import get_db
from app.models.document import Document
from app.models.user import User
from app.schemas.analytics import DocumentAnalyticsResponse

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/documents", response_model=DocumentAnalyticsResponse)
def document_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    documents = db.query(Document).all()

    return DocumentAnalyticsResponse(
        total_documents=len(documents),
        uploaded_documents=sum(1 for d in documents if d.status == "uploaded"),
        under_review_documents=sum(1 for d in documents if d.status == "under_review"),
        approved_documents=sum(1 for d in documents if d.status == "approved"),
        rejected_documents=sum(1 for d in documents if d.status == "rejected"),
    )