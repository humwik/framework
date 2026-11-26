from utils import next_id


def add_category(categories: list[dict], name: str) -> dict:
    """Добавить категорию в список и вернуть созданную запись."""
    category = {"id": next_id(categories), "name": name}
    categories.append(category)
    return category


def find_category(categories: list[dict], category_id: int) -> dict | None:
    """Найти категорию по идентификатору или вернуть None."""
    return next(
        (category for category in categories if category["id"] == category_id),
        None,
    )
