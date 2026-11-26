from templates import add_template, filter_templates_by_fields, sort_templates


def make_template(template_id: int, fields: list[str]) -> dict:
    return {
        "id": template_id,
        "title": f"Шаблон {template_id}",
        "category_id": 1,
        "fields": fields,
        "is_published": True,
    }


def test_add_template_creates_unpublished_template():
    templates: list[dict] = []
    template = add_template(templates, "Акт", 2, ["client", "amount"])
    assert len(templates) == 1
    assert template["id"] == 1
    assert template["is_published"] is False


def test_filter_templates_by_fields_keeps_large_templates():
    templates = [make_template(1, ["a"]), make_template(2, ["a", "b", "c"])]
    result = filter_templates_by_fields(templates, 2)
    assert [template["id"] for template in result] == [2]


def test_sort_templates_by_fields_descending():
    templates = [make_template(1, ["a"]), make_template(2, ["a", "b", "c"])]
    result = sort_templates(templates)
    assert [template["id"] for template in result] == [2, 1]
