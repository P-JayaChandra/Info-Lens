"""API v1 router for the background_jobs domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.background_jobs.background_jobs_service_01 import (
    Background_jobsConfig1,
    Background_jobsProcessor1,
    Background_jobsState1,
)

router = build_domain_router(
    domain="background_jobs",
    prefix="/background_jobs",
    tag="Background Jobs",
    config_cls=Background_jobsConfig1,
    state_cls=Background_jobsState1,
    processor_cls=Background_jobsProcessor1,
)
