"""API v1 router for the citations domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.citations.citations_service_01 import (
    CitationsConfig1,
    CitationsProcessor1,
    CitationsState1,
)

router = build_domain_router(
    domain="citations",
    prefix="/citations",
    tag="Citations",
    config_cls=CitationsConfig1,
    state_cls=CitationsState1,
    processor_cls=CitationsProcessor1,
)
