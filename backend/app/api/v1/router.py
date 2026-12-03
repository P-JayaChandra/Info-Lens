"""Primary API v1 router aggregating core and domain subsystem routers."""

import importlib
from typing import Tuple

from fastapi import APIRouter
from app.api.v1 import health

DOMAIN_ENDPOINT_MODULES: Tuple[str, ...] = (
    "admin",
    "analytics",
    "background_jobs",
    "caching",
    "chat",
    "chunking",
    "citations",
    "common",
    "conversations",
    "document_comparison",
    "documents",
    "embeddings",
    "exam_papers",
    "extraction",
    "flashcards",
    "ingestion",
    "integrations",
    "notifications",
    "observability",
    "preprocessing",
    "question_generation",
    "quiz",
    "rag",
    "rate_limiting",
    "retrieval",
    "search",
    "storage",
    "summarization",
    "vector_store",
)

api_v1_router = APIRouter()

# Core system routes
api_v1_router.include_router(health.router)

# Domain subsystem routes
for _module_name in DOMAIN_ENDPOINT_MODULES:
    _mod = importlib.import_module(f"app.api.v1.endpoints.{_module_name}")
    api_v1_router.include_router(_mod.router)
