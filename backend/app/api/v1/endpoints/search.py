"""API v1 router for the search domain."""

from app.api.v1.endpoints._domain_factory import build_domain_router
from app.search.search_service_01 import (
    SearchConfig1,
    SearchProcessor1,
    SearchState1,
)

router = build_domain_router(
    domain="search",
    prefix="/search",
    tag="Search",
    config_cls=SearchConfig1,
    state_cls=SearchState1,
    processor_cls=SearchProcessor1,
)
