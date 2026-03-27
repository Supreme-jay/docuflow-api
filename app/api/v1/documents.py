from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.api.deps import get_current_user, require_admin
from app.core.database import get_db
from app.models.document import Document
from app.models.audit_log import AuditLog
from app.models.user import User
from app.schemas.document import DocumentCreate, DocumentResponse, DocumentUpdateStatus
from app.services.document_ai_service import classify_document

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post("/", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
def create_document(
    payload: DocumentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    ai_result = classify_document(payload.title, payload.file_name, payload.file_type)

    document = Document(
        title=payload.title,
        file_name=payload.file_name,
        file_type=payload.file_type,
        document_type=ai_result.get("document_type", "unknown"),
        extracted_data=ai_result.get("extracted_data"),
        summary=ai_result.get("summary"),
        uploaded_by=current_user.id,
    )
    db.add(document)
    db.commit()
    db.refresh(document)

    audit_log = AuditLog(
        document_id=document.id,
        action="document_uploaded",
        actor_id=current_user.id,
    )
    db.add(audit_log)
    db.commit()

    return document


@router.get("/", response_model=list[DocumentResponse])
def list_documents(
    status_filter: str | None = Query(default=None, alias="status"),
    document_type: str | None = Query(default=None),
    search: str | None = Query(default=None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(Document)

    if status_filter:
        query = query.filter(Document.status == status_filter)

    if document_type:
        query = query.filter(Document.document_type == document_type)

    if search:
        query = query.filter(
            or_(
                Document.title.ilike(f"%{search}%"),
                Document.file_name.ilike(f"%{search}%"),
                Document.file_type.ilike(f"%{search}%"),
            )
        )

    return query.order_by(Document.id.desc()).all()


@router.get("/{document_id}", response_model=DocumentResponse)
def get_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    return document


@router.patch("/{document_id}/status", response_model=DocumentResponse)
def update_document_status(
    document_id: int,
    payload: DocumentUpdateStatus,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")

    document.status = payload.status
    db.commit()
    db.refresh(document)

    audit_log = AuditLog(
        document_id=document.id,
        action=f"status_changed_to_{payload.status}",
        actor_id=current_user.id,
    )
    db.add(audit_log)
    db.commit()

    return document