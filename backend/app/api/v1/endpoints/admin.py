"""API v1 router for the admin domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.admin.admin_service_01 import (
    AdminConfig1,
    AdminProcessor1,
    AdminState1,
)

router = build_domain_router(
    domain="admin",
    prefix="/admin",
    tag="Admin",
    config_cls=AdminConfig1,
    state_cls=AdminState1,
    processor_cls=AdminProcessor1,
)
