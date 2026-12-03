"""API v1 router for the ingestion domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.ingestion.ingestion_service_01 import (
    IngestionConfig1,
    IngestionProcessor1,
    IngestionState1,
)

router = build_domain_router(
    domain="ingestion",
    prefix="/ingestion",
    tag="Ingestion",
    config_cls=IngestionConfig1,
    state_cls=IngestionState1,
    processor_cls=IngestionProcessor1,
)
