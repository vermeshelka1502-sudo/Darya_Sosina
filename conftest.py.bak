"""Общие фикстуры pytest."""
import random
import string

import pytest

from api.scooter_api import ScooterApi


@pytest.fixture(scope="session")
def api() -> ScooterApi:
    return ScooterApi()


def random_suffix(length: int = 6) -> str:
    return "".join(random.choices(string.ascii_lowercase + string.digits, k=length))


@pytest.fixture
def order_payload() -> dict:
    """Данные нового заказа. track и id клиент не передаёт — их выдаёт сервер."""
    return {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": "4",
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2026-12-20",
        "comment": "Saske, come back to Konoha " + random_suffix(),
        "color": ["BLACK"],
    }
