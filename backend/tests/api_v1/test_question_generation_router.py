"""Router integration tests for the question_generation API v1 endpoints."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parents[2]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.api.v1.endpoints.question_generation import router as domain_router


def _create_test_client() -> TestClient:
    app = FastAPI()
    app.include_router(domain_router, prefix="/api/v1")
    return TestClient(app)


def test_question_generation_status_and_execute_flow() -> None:
    client = _create_test_client()
    status_res = client.get("/api/v1/question_generation/status")
    assert status_res.status_code == 200
    status_body = status_res.json()
    assert status_body["domain"] == "question_generation"
    assert status_body["enabled"] is True

    exec_res = client.post(
        "/api/v1/question_generation/execute",
        json={"items": [{"score": 0.85, "weight": 1.2}], "scale_factor": 1.0, "operation": 1},
    )
    assert exec_res.status_code == 200
    exec_body = exec_res.json()
    assert exec_body["domain"] == "question_generation"
    assert exec_body["batch_size"] == 1
    assert len(exec_body["results"]) == 1

    metrics_res = client.get("/api/v1/question_generation/metrics")
    assert metrics_res.status_code == 200
    assert metrics_res.json()["processed_count"] >= 1

    reset_res = client.post("/api/v1/question_generation/reset")
    assert reset_res.status_code == 200
    assert reset_res.json()["reset"] is True


def test_question_generation_validation_rejects_empty_items() -> None:
    client = _create_test_client()
    bad_res = client.post(
        "/api/v1/question_generation/execute",
        json={"items": [], "operation": 1},
    )
    assert bad_res.status_code == 422
