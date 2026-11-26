from utils import next_id

from .categories import Category, find_category


def get_template_status(is_published: bool) -> str:
    """Вернуть текстовый статус шаблона."""
    if is_published:
        return "Шаблон опубликован, документы можно создавать"
    return "Шаблон на доработке, создание документов недоступно"


class Template:
    """Шаблон документа с набором полей для заполнения."""

    def __init__(
        self,
        template_id: int,
        title: str,
        category: Category,
        fields: list[str],
        is_published: bool = False,
    ) -> None:
        self.id = template_id
        self.title = title
        self.category = category
        self.fields = fields
        self.is_published = is_published

    @property
    def fields_count(self) -> int:
        """Количество полей для заполнения."""
        return len(self.fields)

    def publish(self) -> None:
        """Опубликовать шаблон для создания документов."""
        self.is_published = True

    @classmethod
    def from_data(
        cls,
        data: dict,
        categories: list[Category],
    ) -> "Template":
        """Создать шаблон из записи JSON, связав его с категорией."""
        category = find_category(categories, data["category_id"])
        if category is None:
            message = f"Шаблон {data['id']} ссылается на неизвестную категорию"
            raise ValueError(message)
        return cls(
            data["id"],
            data["title"],
            category,
            data["fields"],
            data["is_published"],
        )

    def __str__(self) -> str:
        return f"{self.title} | полей: {self.fields_count} | {self.category}"


def add_template(
    templates: list[Template],
    title: str,
    category: Category,
    fields: list[str],
) -> Template:
    """Добавить шаблон на доработке в список и вернуть его."""
    template = Template(
        next_id(item.id for item in templates),
        title,
        category,
        fields,
    )
    templates.append(template)
    return template


def find_template_by_id(
    templates: list[Template],
    template_id: int,
) -> Template | None:
    """Найти шаблон по идентификатору или вернуть None."""
    return next(
        (template for template in templates if template.id == template_id),
        None,
    )


def find_templates(templates: list[Template], query: str) -> list[Template]:
    """Найти шаблоны, в названии которых есть подстрока query."""
    query = query.lower()
    return [
        template for template in templates
        if query in template.title.lower()
    ]


def filter_templates_by_fields(
    templates: list[Template],
    min_fields: int,
) -> list[Template]:
    """Отобрать шаблоны, в которых полей не меньше min_fields."""
    return list(
        template for template in templates
        if template.fields_count >= min_fields
    )


def sort_templates(templates: list[Template]) -> list[Template]:
    """Вернуть шаблоны, отсортированные по количеству полей по убыванию."""
    return sorted(
        templates,
        key=lambda template: template.fields_count,
        reverse=True,
    )


def publish_template(templates: list[Template], template_id: int) -> bool:
    """Опубликовать шаблон. Вернуть False, если шаблон не найден."""
    template = find_template_by_id(templates, template_id)
    if template is None:
        return False
    template.publish()
    return True
