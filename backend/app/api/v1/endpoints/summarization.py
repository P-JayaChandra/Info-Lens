"""API v1 router for the summarization domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.summarization.summarization_service_01 import (
    SummarizationConfig1,
    SummarizationProcessor1,
    SummarizationState1,
)

router = build_domain_router(
    domain="summarization",
    prefix="/summarization",
    tag="Summarization",
    config_cls=SummarizationConfig1,
    state_cls=SummarizationState1,
    processor_cls=SummarizationProcessor1,
)
