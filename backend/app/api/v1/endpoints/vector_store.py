"""API v1 router for the vector_store domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.vector_store.vector_store_service_01 import (
    Vector_storeConfig1,
    Vector_storeProcessor1,
    Vector_storeState1,
)

router = build_domain_router(
    domain="vector_store",
    prefix="/vector_store",
    tag="Vector Store",
    config_cls=Vector_storeConfig1,
    state_cls=Vector_storeState1,
    processor_cls=Vector_storeProcessor1,
)
