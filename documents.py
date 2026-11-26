from datetime import date

from templates import find_template_by_id
from users import find_user_by_id
from utils import next_id


def is_document_available(
    documents: list[dict],
    template_id: int,
    user_id: int,
    created_date: date,
) -> bool:
    """Проверить, нет ли у пользователя документа по шаблону на эту дату."""
    for document in documents:
        if (
            document["template_id"] == template_id
            and document["user_id"] == user_id
            and document["created_date"] == created_date.isoformat()
        ):
            return False
    return True


def create_document(
    documents: list[dict],
    templates: list[dict],
    users: list[dict],
    template_id: int,
    user_id: int,
    created_date: date,
) -> dict | None:
    """Создать документ по опубликованному шаблону.

    Возвращает None, если шаблон или пользователь не найдены, шаблон
    не опубликован или документ по шаблону на эту дату уже существует.
    """
    template = find_template_by_id(templates, template_id)
    if template is None or not template["is_published"]:
        return None
    if find_user_by_id(users, user_id) is None:
        return None
    if not is_document_available(
        documents, template_id, user_id, created_date
    ):
        return None
    document = {
        "id": next_id(documents),
        "template_id": template_id,
        "user_id": user_id,
        "created_date": created_date.isoformat(),
    }
    documents.append(document)
    return document


def cancel_document(documents: list[dict], document_id: int) -> bool:
    """Удалить документ из списка. Вернуть False, если документ не найден."""
    for index, document in enumerate(documents):
        if document["id"] == document_id:
            del documents[index]
            return True
    return False


def format_document_title(template_title: str, created_date: date) -> str:
    """Сформировать название документа с датой создания."""
    return f"{template_title} от {created_date:%d.%m.%Y}"
