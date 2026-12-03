"""API v1 router for the preprocessing domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.preprocessing.preprocessing_service_01 import (
    PreprocessingConfig1,
    PreprocessingProcessor1,
    PreprocessingState1,
)

router = build_domain_router(
    domain="preprocessing",
    prefix="/preprocessing",
    tag="Preprocessing",
    config_cls=PreprocessingConfig1,
    state_cls=PreprocessingState1,
    processor_cls=PreprocessingProcessor1,
)
