"""API v1 router for the analytics domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.analytics.analytics_service_01 import (
    AnalyticsConfig1,
    AnalyticsProcessor1,
    AnalyticsState1,
)

router = build_domain_router(
    domain="analytics",
    prefix="/analytics",
    tag="Analytics",
    config_cls=AnalyticsConfig1,
    state_cls=AnalyticsState1,
    processor_cls=AnalyticsProcessor1,
)
