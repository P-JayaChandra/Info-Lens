"""API v1 router for the integrations domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.integrations.integrations_service_01 import (
    IntegrationsConfig1,
    IntegrationsProcessor1,
    IntegrationsState1,
)

router = build_domain_router(
    domain="integrations",
    prefix="/integrations",
    tag="Integrations",
    config_cls=IntegrationsConfig1,
    state_cls=IntegrationsState1,
    processor_cls=IntegrationsProcessor1,
)
