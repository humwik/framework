import json
from dataclasses import dataclass
from pathlib import Path

from models import Category, Document, Template, User

DATA_DIR = Path(__file__).resolve().parent / "data"


@dataclass
class Catalog:
    """Все коллекции объектов приложения."""

    categories: list[Category]
    templates: list[Template]
    users: list[User]
    documents: list[Document]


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


def load_catalog() -> Catalog:
    """Загрузить JSON-файлы и восстановить объекты со связями."""
    try:
        categories = [
            Category.from_data(item) for item in load_records("categories")
        ]
        users = [User.from_data(item) for item in load_records("users")]
        templates = [
            Template.from_data(item, categories)
            for item in load_records("templates")
        ]
        documents = [
            Document.from_data(item, templates, users)
            for item in load_records("documents")
        ]
    except (KeyError, TypeError) as error:
        message = f"Некорректная структура данных, нет поля {error}"
        raise ValueError(message) from error
    return Catalog(categories, templates, users, documents)


def save_catalog(catalog: Catalog) -> None:
    """Сохранить объекты в JSON, заменив ссылки на идентификаторы."""
    save_records(
        "categories",
        [{"id": item.id, "name": item.name} for item in catalog.categories],
    )
    save_records(
        "users",
        [
            {"id": item.id, "name": item.name, "email": item.email}
            for item in catalog.users
        ],
    )
    save_records(
        "templates",
        [
            {
                "id": item.id,
                "title": item.title,
                "category_id": item.category.id,
                "fields": item.fields,
                "is_published": item.is_published,
            }
            for item in catalog.templates
        ],
    )
    save_records(
        "documents",
        [
            {
                "id": item.id,
                "template_id": item.template.id,
                "user_id": item.user.id,
                "created_date": item.created_date.isoformat(),
                "is_cancelled": item.is_cancelled,
            }
            for item in catalog.documents
        ],
    )
