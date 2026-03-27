from fastapi import FastAPI
from app.api.v1.auth import router as auth_router
from app.api.v1.documents import router as documents_router
from app.api.v1.notes import router as notes_router
from app.api.v1.analytics import router as analytics_router
from app.api.v1.audit_logs import router as audit_logs_router

app = FastAPI(
    title="DocuFlow API",
    description="Intelligent document processing and approval workflow backend",
    version="1.0.0",
)

app.include_router(auth_router, prefix="/api/v1")
app.include_router(documents_router, prefix="/api/v1")
app.include_router(notes_router, prefix="/api/v1")
app.include_router(analytics_router, prefix="/api/v1")
app.include_router(audit_logs_router, prefix="/api/v1")


@app.get("/")
def root():
    return {"message": "DocuFlow API is running"}