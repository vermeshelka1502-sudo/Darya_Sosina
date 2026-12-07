"""Настройки тестового стенда.

Адрес стенда можно переопределить переменной окружения BASE_URL,
чтобы один и тот же проект работал с разными серверами.
"""
import os

BASE_URL = os.getenv(
    "BASE_URL",
    "https://4b400b74-d971-401c-9f22-70312456070e.serverhub.praktikum-services.ru",
).rstrip("/")

API_PREFIX = "/api/v1"
TIMEOUT = 15
