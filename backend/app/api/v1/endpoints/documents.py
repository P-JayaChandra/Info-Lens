"""API v1 router for the documents domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.documents.documents_service_01 import (
    DocumentsConfig1,
    DocumentsProcessor1,
    DocumentsState1,
)

router = build_domain_router(
    domain="documents",
    prefix="/documents",
    tag="Documents",
    config_cls=DocumentsConfig1,
    state_cls=DocumentsState1,
    processor_cls=DocumentsProcessor1,
)
