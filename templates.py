from utils import next_id


def get_template_status(is_published: bool) -> str:
    """Вернуть текстовый статус шаблона."""
    if is_published:
        return "Шаблон опубликован, документы можно создавать"
    return "Шаблон на доработке, создание документов недоступно"


def add_template(
    templates: list[dict],
    title: str,
    category_id: int,
    fields: list[str],
) -> dict:
    """Добавить шаблон в статусе «на доработке» и вернуть его запись."""
    template = {
        "id": next_id(templates),
        "title": title,
        "category_id": category_id,
        "fields": fields,
        "is_published": False,
    }
    templates.append(template)
    return template


def find_template_by_id(
    templates: list[dict],
    template_id: int,
) -> dict | None:
    """Найти шаблон по идентификатору или вернуть None."""
    return next(
        (template for template in templates if template["id"] == template_id),
        None,
    )


def find_templates(templates: list[dict], query: str) -> list[dict]:
    """Найти шаблоны, в названии которых есть подстрока query."""
    query = query.lower()
    return [
        template for template in templates
        if query in template["title"].lower()
    ]


def filter_templates_by_fields(
    templates: list[dict],
    min_fields: int,
) -> list[dict]:
    """Отобрать шаблоны, в которых полей не меньше min_fields."""
    return list(
        template for template in templates
        if len(template["fields"]) >= min_fields
    )


def sort_templates(templates: list[dict]) -> list[dict]:
    """Вернуть шаблоны, отсортированные по количеству полей по убыванию."""
    return sorted(
        templates,
        key=lambda template: len(template["fields"]),
        reverse=True,
    )


def publish_template(templates: list[dict], template_id: int) -> bool:
    """Опубликовать шаблон. Вернуть False, если шаблон не найден."""
    template = find_template_by_id(templates, template_id)
    if template is None:
        return False
    template["is_published"] = True
    return True
