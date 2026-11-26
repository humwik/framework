from utils import next_id


class Category:
    """Категория, к которой относятся шаблоны."""

    def __init__(self, category_id: int, name: str) -> None:
        self.id = category_id
        self.name = name

    @classmethod
    def from_data(cls, data: dict) -> "Category":
        """Создать категорию из записи JSON."""
        return cls(data["id"], data["name"])

    def __str__(self) -> str:
        return self.name


def add_category(categories: list[Category], name: str) -> Category:
    """Создать категорию, добавить её в список и вернуть."""
    category = Category(next_id(item.id for item in categories), name)
    categories.append(category)
    return category


def find_category(
    categories: list[Category],
    category_id: int,
) -> Category | None:
    """Найти категорию по идентификатору или вернуть None."""
    return next(
        (category for category in categories if category.id == category_id),
        None,
    )
