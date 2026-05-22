import random

from src.application.interfaces.postgres.services import GroupOrderService
from copy import deepcopy
import pytest
import pytest_asyncio
from src.domain.values import Id, OrderIdx
from src.domain.entities.section import Section
import uuid

from src.infrastructure.postgres.tables import section_table
from sqlalchemy import select


@pytest_asyncio.fixture
async def section_order_service(container):
    return await container.get(GroupOrderService)








