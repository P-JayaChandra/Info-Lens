"""API v1 router for the retrieval domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.retrieval.retrieval_service_01 import (
    RetrievalConfig1,
    RetrievalProcessor1,
    RetrievalState1,
)

router = build_domain_router(
    domain="retrieval",
    prefix="/retrieval",
    tag="Retrieval",
    config_cls=RetrievalConfig1,
    state_cls=RetrievalState1,
    processor_cls=RetrievalProcessor1,
)
