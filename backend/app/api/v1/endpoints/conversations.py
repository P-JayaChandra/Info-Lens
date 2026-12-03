"""API v1 router for the conversations domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.conversations.conversations_service_01 import (
    ConversationsConfig1,
    ConversationsProcessor1,
    ConversationsState1,
)

router = build_domain_router(
    domain="conversations",
    prefix="/conversations",
    tag="Conversations",
    config_cls=ConversationsConfig1,
    state_cls=ConversationsState1,
    processor_cls=ConversationsProcessor1,
)
