"""API v1 router for the question_generation domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.question_generation.question_generation_service_01 import (
    Question_generationConfig1,
    Question_generationProcessor1,
    Question_generationState1,
)

router = build_domain_router(
    domain="question_generation",
    prefix="/question_generation",
    tag="Question Generation",
    config_cls=Question_generationConfig1,
    state_cls=Question_generationState1,
    processor_cls=Question_generationProcessor1,
)
