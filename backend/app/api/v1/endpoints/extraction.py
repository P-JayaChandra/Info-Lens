"""API v1 router for the extraction domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.extraction.extraction_service_01 import (
    ExtractionConfig1,
    ExtractionProcessor1,
    ExtractionState1,
)

router = build_domain_router(
    domain="extraction",
    prefix="/extraction",
    tag="Extraction",
    config_cls=ExtractionConfig1,
    state_cls=ExtractionState1,
    processor_cls=ExtractionProcessor1,
)
