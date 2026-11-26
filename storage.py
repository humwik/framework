import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_NAMES = ("categories", "templates", "users", "documents")


def load_records(name: str) -> list[dict]:
    """Загрузить записи из файла data/<name>.json.

    Отсутствующий файл считается пустым списком. Файл с некорректным
    JSON вызывает ValueError.
    """
    path = DATA_DIR / f"{name}.json"
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        message = f"Файл {path.name} содержит некорректный JSON"
        raise ValueError(message) from error


def save_records(name: str, records: list[dict]) -> None:
    """Сохранить записи в файл data/<name>.json."""
    DATA_DIR.mkdir(exist_ok=True)
    path = DATA_DIR / f"{name}.json"
    with open(path, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)


def load_all() -> dict[str, list[dict]]:
    """Загрузить все коллекции приложения."""
    return {name: load_records(name) for name in DATA_NAMES}


def save_all(data: dict[str, list[dict]]) -> None:
    """Сохранить все коллекции приложения."""
    for name, records in data.items():
        save_records(name, records)
