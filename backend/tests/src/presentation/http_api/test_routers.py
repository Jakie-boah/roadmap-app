from dataclasses import asdict

from fastapi.testclient import TestClient

from src.presentation.http_api.main import app_factory


client = TestClient(app_factory())


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_section_creation(logger, section_dto):
    response = client.post("/roadmap/section", json=asdict(section_dto))

    logger.info(response.json())
    assert response.status_code == 200


def test_section_creation_errors(logger, section_dto):
    wrong_dto = asdict(section_dto)
    wrong_dto["icon"] = "r" * 100
    response = client.post("/roadmap/section", json=wrong_dto)

    logger.info(response.json())
    assert response.status_code == 400
