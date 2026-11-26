from models import Category, Template
from models.templates import (
    add_template,
    filter_templates_by_fields,
    publish_template,
    sort_templates,
)

CATEGORY = Category(1, "Юридические")


def make_template(template_id: int, fields: list[str]) -> Template:
    title = f"Шаблон {template_id}"
    return Template(template_id, title, CATEGORY, fields, True)


def test_add_template_creates_unpublished_template():
    templates: list[Template] = []
    template = add_template(templates, "Акт", CATEGORY, ["client", "amount"])
    assert len(templates) == 1
    assert template.id == 1
    assert template.fields_count == 2
    assert template.is_published is False


def test_publish_template_changes_state():
    templates = [Template(1, "Акт", CATEGORY, ["a"])]
    assert publish_template(templates, 1) is True
    assert templates[0].is_published is True


def test_filter_and_sort_templates():
    small = make_template(1, ["a"])
    large = make_template(2, ["a", "b", "c"])
    templates = [small, large]
    assert filter_templates_by_fields(templates, 2) == [large]
    assert sort_templates(templates)[0] is large
