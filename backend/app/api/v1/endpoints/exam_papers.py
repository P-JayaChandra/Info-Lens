"""API v1 router for the exam_papers domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.exam_papers.exam_papers_service_01 import (
    Exam_papersConfig1,
    Exam_papersProcessor1,
    Exam_papersState1,
)

router = build_domain_router(
    domain="exam_papers",
    prefix="/exam_papers",
    tag="Exam Papers",
    config_cls=Exam_papersConfig1,
    state_cls=Exam_papersState1,
    processor_cls=Exam_papersProcessor1,
)
