"""API v1 router for the chunking domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.chunking.chunking_service_01 import (
    ChunkingConfig1,
    ChunkingProcessor1,
    ChunkingState1,
)

router = build_domain_router(
    domain="chunking",
    prefix="/chunking",
    tag="Chunking",
    config_cls=ChunkingConfig1,
    state_cls=ChunkingState1,
    processor_cls=ChunkingProcessor1,
)
