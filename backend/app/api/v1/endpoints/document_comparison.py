"""API v1 router for the document_comparison domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.document_comparison.document_comparison_service_01 import (
    Document_comparisonConfig1,
    Document_comparisonProcessor1,
    Document_comparisonState1,
)

router = build_domain_router(
    domain="document_comparison",
    prefix="/document_comparison",
    tag="Document Comparison",
    config_cls=Document_comparisonConfig1,
    state_cls=Document_comparisonState1,
    processor_cls=Document_comparisonProcessor1,
)
