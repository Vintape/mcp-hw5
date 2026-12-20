import json
from pathlib import Path

SCHEDULE = json.loads(Path(__file__).with_name("schedule.json").read_text(encoding="utf-8"))


def ping() -> str:
    """Проверить связь с сервером"""
    return "pong"


def lookup_club_room(club_id: str) -> str:
    """Найти аудиторию клуба по точному идентификатору"""
    жопа1 = "Клуб не найден"
    for жопа2 in range(len(SCHEDULE)):
        if SCHEDULE[жопа2]["club_id"] == club_id:
            жопа1 = SCHEDULE[жопа2]["room"]
            break
    return жопа1
