from datetime import date

from models import Category, Document, Template, User
from models.documents import (
    cancel_document,
    create_document,
    is_document_available,
)

CATEGORY = Category(1, "Юридические")
USER = User(1, "Иванова Мария", "ivanova@example.com")
DAY = date(2026, 9, 15)


def make_template(is_published: bool) -> Template:
    return Template(1, "Договор", CATEGORY, ["client"], is_published)


def test_create_document_requires_published_template():
    result = create_document([], make_template(False), USER, DAY)
    assert result is None


def test_same_user_cannot_create_duplicate_document_on_same_date():
    template = make_template(True)
    documents: list[Document] = []
    first = create_document(documents, template, USER, DAY)
    second = create_document(documents, template, USER, DAY)
    assert first is not None
    assert second is None
    assert len(documents) == 1


def test_cancelled_document_keeps_record_and_frees_date():
    template = make_template(True)
    documents: list[Document] = []
    document = create_document(documents, template, USER, DAY)
    assert cancel_document(documents, document.id) is True
    assert document.is_cancelled is True
    assert len(documents) == 1
    assert is_document_available(documents, template, USER, DAY) is True
