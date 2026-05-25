from dataclasses import asdict
from src.domain.values import Id, OrderIdx
import pytest
from fastapi.testclient import TestClient

from src.application.dto.group import GroupDTO
from src.application.dto.item import ItemDTO
from src.presentation.http_api.main import app_factory

import random
import uuid


@pytest.fixture
def client():
    with TestClient(app_factory()) as c:
        yield c


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_section_creation(logger, client, section_dto):
    response = client.post("/roadmap/section", json=asdict(section_dto))

    logger.info(response.json())
    assert response.status_code == 200


def test_section_creation_errors(logger, client, section_dto):
    wrong_dto = asdict(section_dto)
    wrong_dto["icon"] = "r" * 100
    response = client.post("/roadmap/section", json=wrong_dto)

    logger.info(response.json())
    assert response.status_code == 400


def test_group_creation(logger, client, section_dto):
    response = client.post("/roadmap/section", json=asdict(section_dto))

    dto = GroupDTO(
        section_id=response.json()["id"],
        title="title",
        order_idx=1,

    )
    response = client.post("/roadmap/group", json=asdict(dto))

    logger.info(response.json())

    assert response.status_code == 200


def test_item_creation(logger, client, section_dto):
    response = client.post("/roadmap/section", json=asdict(section_dto))

    dto = GroupDTO(
        section_id=response.json()["id"],
        title="title",
        order_idx=1,

    )
    response = client.post("/roadmap/group", json=asdict(dto))
    item = ItemDTO(
        group_id=response.json()["id"],
        badge="Must Know",
        text="text",
        is_checked=False,
        order_idx=1,
    )
    response = client.post("/roadmap/item", json=asdict(item))
    logger.info(response.json())
    assert response.status_code == 200


def test_change_section_order(logger, client, mocker):
    mock_postgres_service = mocker.patch(
        "src.infrastructure.postgres.services.section_order.ImplSectionOrderService.bulk_update_order")

    mock_postgres_service.return_value = None

    random_range = list(range(1, 10))
    random.shuffle(random_range)

    payload_data = {
        "new_order":
            [
                {"section_id": str(uuid.uuid4()), "order_idx": order}
                for order in random_range
            ]
    }
    logger.info(payload_data)

    response = client.patch("/roadmap/section/order", json=payload_data)

    mock_postgres_service.assert_awaited_once_with(
        orders=[(Id(uuid.UUID(payload["section_id"])), OrderIdx(payload["order_idx"])) for payload in payload_data["new_order"]],

    )

    logger.info(response.json())

    assert response.status_code == 200
