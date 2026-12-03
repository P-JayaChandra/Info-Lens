"""API v1 router for the storage domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.storage.storage_service_01 import (
    StorageConfig1,
    StorageProcessor1,
    StorageState1,
)

router = build_domain_router(
    domain="storage",
    prefix="/storage",
    tag="Storage",
    config_cls=StorageConfig1,
    state_cls=StorageState1,
    processor_cls=StorageProcessor1,
)
