"""API v1 router for the rate_limiting domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.rate_limiting.rate_limiting_service_01 import (
    Rate_limitingConfig1,
    Rate_limitingProcessor1,
    Rate_limitingState1,
)

router = build_domain_router(
    domain="rate_limiting",
    prefix="/rate_limiting",
    tag="Rate Limiting",
    config_cls=Rate_limitingConfig1,
    state_cls=Rate_limitingState1,
    processor_cls=Rate_limitingProcessor1,
)
