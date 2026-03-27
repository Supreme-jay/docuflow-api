from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.database import get_db
from app.models.document import Document
from app.models.review_note import ReviewNote
from app.models.audit_log import AuditLog
from app.models.user import User
from app.schemas.review_note import ReviewNoteCreate, ReviewNoteResponse

router = APIRouter(prefix="/documents", tags=["Review Notes"])


@router.post("/{document_id}/notes", response_model=ReviewNoteResponse, status_code=status.HTTP_201_CREATED)
def create_review_note(
    document_id: int,
    payload: ReviewNoteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")

    note = ReviewNote(
        document_id=document_id,
        author_id=current_user.id,
        content=payload.content,
    )
    db.add(note)
    db.commit()
    db.refresh(note)

    audit_log = AuditLog(
        document_id=document_id,
        action="review_note_added",
        actor_id=current_user.id,
    )
    db.add(audit_log)
    db.commit()

    return note


@router.get("/{document_id}/notes", response_model=list[ReviewNoteResponse])
def list_review_notes(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")

    return db.query(ReviewNote).filter(ReviewNote.document_id == document_id).order_by(ReviewNote.id.desc()).all()