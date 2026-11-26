from datetime import date

from documents import create_document

USERS = [{"id": 1, "name": "Иванова Мария", "email": "ivanova@example.com"}]


def make_template(is_published: bool) -> dict:
    return {
        "id": 1,
        "title": "Договор",
        "category_id": 1,
        "fields": ["client"],
        "is_published": is_published,
    }


def test_create_document_requires_published_template():
    templates = [make_template(is_published=False)]
    result = create_document([], templates, USERS, 1, 1, date(2026, 9, 15))
    assert result is None


def test_same_user_cannot_create_duplicate_document_on_same_date():
    templates = [make_template(is_published=True)]
    documents: list[dict] = []
    day = date(2026, 9, 15)
    first = create_document(documents, templates, USERS, 1, 1, day)
    second = create_document(documents, templates, USERS, 1, 1, day)
    assert first is not None
    assert second is None
    assert len(documents) == 1
