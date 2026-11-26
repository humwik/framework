from collections.abc import Iterable
from datetime import date, datetime


def input_int(prompt: str) -> int:
    """Запросить целое число и повторять запрос при ошибке ввода."""
    while True:
        value = input(prompt).strip()
        try:
            return int(value)
        except ValueError:
            print("Введите целое число")


def input_text(prompt: str) -> str:
    """Запросить непустую строку."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Значение не может быть пустым")


def input_date(prompt: str) -> date:
    """Запросить дату в формате ДД.ММ.ГГГГ и повторять запрос при ошибке."""
    while True:
        value = input(prompt).strip()
        try:
            return datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            print("Введите дату в формате ДД.ММ.ГГГГ")


def next_id(ids: Iterable[int]) -> int:
    """Вернуть свободный идентификатор для новой записи."""
    return max(ids, default=0) + 1
