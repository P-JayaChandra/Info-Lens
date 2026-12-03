"""API v1 router for the flashcards domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.flashcards.flashcards_service_01 import (
    FlashcardsConfig1,
    FlashcardsProcessor1,
    FlashcardsState1,
)

router = build_domain_router(
    domain="flashcards",
    prefix="/flashcards",
    tag="Flashcards",
    config_cls=FlashcardsConfig1,
    state_cls=FlashcardsState1,
    processor_cls=FlashcardsProcessor1,
)
