"""Shared FastAPI router factory for InfoLens domain subsystems."""

from typing import Any, Dict, List, Type

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field


class DomainItemInput(BaseModel):
    """Input payload item evaluated by a domain processor."""

    score: float = Field(default=0.5, ge=0.0, le=100.0)
    weight: float = Field(default=1.0, gt=0.0, le=100.0)
    label: str = Field(default="default", max_length=128)


class DomainExecuteRequest(BaseModel):
    """Request body for executing a domain batch operation."""

    items: List[DomainItemInput] = Field(..., min_length=1, max_length=500)
    scale_factor: float = Field(default=1.0, gt=0.0, le=100.0)
    operation: int = Field(default=1, ge=1, le=10)


class DomainStatusResponse(BaseModel):
    """Operational configuration and counter snapshot for a domain."""

    domain: str
    module_id: str
    enabled: bool
    max_capacity: int
    batch_size: int
    threshold: float
    processed_count: int
    error_count: int


class DomainExecuteResponse(BaseModel):
    """Normalized execution summary returned by a domain operation."""

    domain: str
    operation_id: str
    batch_size: int
    accumulator: float
    mean: float
    results: List[Dict[str, Any]]


class DomainMetricsResponse(BaseModel):
    """Aggregated telemetry and audit counters for a domain."""

    domain: str
    state_name: str
    average_metric: float
    history_count: int
    processed_count: int
    audit_entries: int


def build_domain_router(
    *,
    domain: str,
    prefix: str,
    tag: str,
    config_cls: Type[Any],
    state_cls: Type[Any],
    processor_cls: Type[Any],
) -> APIRouter:
    """Create a standardized APIRouter backed by a domain config, state, and processor."""
    router = APIRouter(prefix=prefix, tags=[tag])
    config = config_cls()
    state = state_cls(name=f"{domain}_runtime")
    processor = processor_cls(config=config)

    @router.get("/status", response_model=DomainStatusResponse)
    def get_domain_status() -> DomainStatusResponse:
        """Return active configuration and processing counters for this domain."""
        return DomainStatusResponse(
            domain=domain,
            module_id=config.module_id,
            enabled=config.enabled,
            max_capacity=config.max_capacity,
            batch_size=config.batch_size,
            threshold=config.threshold,
            processed_count=processor.processed_count,
            error_count=processor.error_count,
        )

    @router.post("/execute", response_model=DomainExecuteResponse)
    def execute_domain_operation(payload: DomainExecuteRequest) -> DomainExecuteResponse:
        """Run a numbered processor operation on the submitted items."""
        op_name = f"execute_operation_{payload.operation}"
        handler = getattr(processor, op_name, None)
        if handler is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Unsupported operation index: {payload.operation}",
            )
        raw_items = [item.model_dump() for item in payload.items]
        summary = handler(raw_items, scale_factor=payload.scale_factor)
        state.record_metric(float(summary["mean"]))
        return DomainExecuteResponse(
            domain=domain,
            operation_id=summary["operation_id"],
            batch_size=summary["batch_size"],
            accumulator=summary["accumulator"],
            mean=summary["mean"],
            results=summary["results"],
        )

    @router.get("/metrics", response_model=DomainMetricsResponse)
    def get_domain_metrics() -> DomainMetricsResponse:
        """Return historical metric averages and audit trail counts."""
        return DomainMetricsResponse(
            domain=domain,
            state_name=state.name,
            average_metric=state.compute_average(),
            history_count=len(state.history),
            processed_count=processor.processed_count,
            audit_entries=len(processor.audit_trail),
        )

    @router.post("/reset")
    def reset_domain_stats() -> Dict[str, Any]:
        """Reset processor counters and audit trail."""
        processor.reset_stats()
        return {"domain": domain, "reset": True}

    return router
