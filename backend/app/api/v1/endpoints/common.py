"""API v1 router for the common domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.common.common_service_01 import (
    CommonConfig1,
    CommonProcessor1,
    CommonState1,
)

router = build_domain_router(
    domain="common",
    prefix="/common",
    tag="Common",
    config_cls=CommonConfig1,
    state_cls=CommonState1,
    processor_cls=CommonProcessor1,
)
