"""API v1 router for the observability domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.observability.observability_service_01 import (
    ObservabilityConfig1,
    ObservabilityProcessor1,
    ObservabilityState1,
)

router = build_domain_router(
    domain="observability",
    prefix="/observability",
    tag="Observability",
    config_cls=ObservabilityConfig1,
    state_cls=ObservabilityState1,
    processor_cls=ObservabilityProcessor1,
)
