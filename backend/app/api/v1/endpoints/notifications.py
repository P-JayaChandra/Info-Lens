"""API v1 router for the notifications domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.notifications.notifications_service_01 import (
    NotificationsConfig1,
    NotificationsProcessor1,
    NotificationsState1,
)

router = build_domain_router(
    domain="notifications",
    prefix="/notifications",
    tag="Notifications",
    config_cls=NotificationsConfig1,
    state_cls=NotificationsState1,
    processor_cls=NotificationsProcessor1,
)
