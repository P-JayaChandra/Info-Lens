"""API v1 router for the chat domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.chat.chat_service_01 import (
    ChatConfig1,
    ChatProcessor1,
    ChatState1,
)

router = build_domain_router(
    domain="chat",
    prefix="/chat",
    tag="Chat",
    config_cls=ChatConfig1,
    state_cls=ChatState1,
    processor_cls=ChatProcessor1,
)
