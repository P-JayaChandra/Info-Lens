"""API v1 router for the quiz domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.quiz.quiz_service_01 import (
    QuizConfig1,
    QuizProcessor1,
    QuizState1,
)

router = build_domain_router(
    domain="quiz",
    prefix="/quiz",
    tag="Quiz",
    config_cls=QuizConfig1,
    state_cls=QuizState1,
    processor_cls=QuizProcessor1,
)
