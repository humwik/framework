from datetime import date

from utils import next_id

from .templates import Template, find_template_by_id
from .users import User, find_user_by_id


def format_document_title(template_title: str, created_date: date) -> str:
    """Сформировать название документа с датой создания."""
    return f"{template_title} от {created_date:%d.%m.%Y}"


class Document:
    """Документ, созданный пользователем по шаблону."""

    def __init__(
        self,
        document_id: int,
        template: Template,
        user: User,
        created_date: date,
        is_cancelled: bool = False,
    ) -> None:
        self.id = document_id
        self.template = template
        self.user = user
        self.created_date = created_date
        self.is_cancelled = is_cancelled

    @property
    def is_active(self) -> bool:
        """Документ активен, если его не отменили."""
        return not self.is_cancelled

    def cancel(self) -> None:
        """Отменить документ. Запись остаётся в коллекции."""
        self.is_cancelled = True

    @classmethod
    def from_data(
        cls,
        data: dict,
        templates: list[Template],
        users: list[User],
    ) -> "Document":
        """Создать документ из записи JSON, связав его с шаблоном и автором."""
        template = find_template_by_id(templates, data["template_id"])
        user = find_user_by_id(users, data["user_id"])
        if template is None or user is None:
            message = f"Документ {data['id']} ссылается на неизвестные данные"
            raise ValueError(message)
        created_date = date.fromisoformat(data["created_date"])
        return cls(
            data["id"],
            template,
            user,
            created_date,
            data["is_cancelled"],
        )

    def __str__(self) -> str:
        title = format_document_title(self.template.title, self.created_date)
        status = " (отменён)" if self.is_cancelled else ""
        return f"{title} | автор: {self.user.name}{status}"


def is_document_available(
    documents: list[Document],
    template: Template,
    user: User,
    created_date: date,
) -> bool:
    """Проверить, нет ли у пользователя активного документа по шаблону."""
    return not any(
        document.is_active
        and document.template is template
        and document.user is user
        and document.created_date == created_date
        for document in documents
    )


def create_document(
    documents: list[Document],
    template: Template,
    user: User,
    created_date: date,
) -> Document | None:
    """Создать документ по опубликованному шаблону.

    Возвращает None, если шаблон не опубликован или у пользователя уже
    есть активный документ по этому шаблону на эту дату.
    """
    if not template.is_published:
        return None
    if not is_document_available(documents, template, user, created_date):
        return None
    document = Document(
        next_id(item.id for item in documents),
        template,
        user,
        created_date,
    )
    documents.append(document)
    return document


def cancel_document(documents: list[Document], document_id: int) -> bool:
    """Отменить документ по идентификатору. Вернуть False, если не найден."""
    for document in documents:
        if document.id == document_id:
            document.cancel()
            return True
    return False
