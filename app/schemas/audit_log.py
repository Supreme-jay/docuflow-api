from pydantic import BaseModel


class AuditLogResponse(BaseModel):
    id: int
    document_id: int
    action: str
    actor_id: int

    class Config:
        from_attributes = True