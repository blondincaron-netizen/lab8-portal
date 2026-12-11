"""Облік запитів на підтримку вебпорталу факультету."""

import json
from pathlib import Path

CHANNELS = ("пошта", "телефон", "особисто")
PRIORITIES = ("високий", "середній", "низький")
OPEN_STATUSES = ("новий", "в роботі")


def load_requests(path):
    """Читає запити з JSON-файлу. Якщо файлу ще немає, список порожній."""
    path = Path(path)
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_requests(path, requests):
    text = json.dumps(requests, ensure_ascii=False, indent=2)
    Path(path).write_text(text, encoding="utf-8")


def create_request(requests, description, channel, priority):
    """Перевіряє поля, додає запит до списку й повертає його."""
    description = description.strip()
    if not description:
        raise ValueError("Опис запиту обов'язковий")
    if channel not in CHANNELS:
        raise ValueError("Невідомий канал: " + channel)
    if priority not in PRIORITIES:
        raise ValueError("Невідомий пріоритет: " + priority)

    number = max((r["number"] for r in requests), default=0) + 1
    request = {
        "number": number,
        "description": description,
        "channel": channel,
        "priority": priority,
        "status": "новий",
    }
    requests.append(request)
    return request


def open_requests(requests):
    """Повертає лише відкриті запити: нові й ті, що в роботі."""
    return [request for request in requests if request["status"] in OPEN_STATUSES]
