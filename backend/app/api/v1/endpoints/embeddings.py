"""API v1 router for the embeddings domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.embeddings.embeddings_service_01 import (
    EmbeddingsConfig1,
    EmbeddingsProcessor1,
    EmbeddingsState1,
)

router = build_domain_router(
    domain="embeddings",
    prefix="/embeddings",
    tag="Embeddings",
    config_cls=EmbeddingsConfig1,
    state_cls=EmbeddingsState1,
    processor_cls=EmbeddingsProcessor1,
)
