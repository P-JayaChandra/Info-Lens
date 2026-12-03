"""API v1 router for the rag domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.rag.rag_service_01 import (
    RagConfig1,
    RagProcessor1,
    RagState1,
)

router = build_domain_router(
    domain="rag",
    prefix="/rag",
    tag="Rag",
    config_cls=RagConfig1,
    state_cls=RagState1,
    processor_cls=RagProcessor1,
)
