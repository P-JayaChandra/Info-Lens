"""API v1 router for the caching domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.caching.caching_service_01 import (
    CachingConfig1,
    CachingProcessor1,
    CachingState1,
)

router = build_domain_router(
    domain="caching",
    prefix="/caching",
    tag="Caching",
    config_cls=CachingConfig1,
    state_cls=CachingState1,
    processor_cls=CachingProcessor1,
)
