from models import Template, User
from models.categories import add_category, find_category
from models.documents import cancel_document, create_document
from models.templates import (
    add_template,
    filter_templates_by_fields,
    find_template_by_id,
    find_templates,
    get_template_status,
    publish_template,
    sort_templates,
)
from models.users import add_user, find_user_by_id, find_users
from storage import Catalog, load_catalog, save_catalog
from utils import input_date, input_int, input_text

MENU = """
=== Сервис создания шаблонов документов ===
1. Показать категории
2. Добавить категорию
3. Показать шаблоны
4. Найти шаблон по названию
5. Отобрать шаблоны по количеству полей
6. Добавить шаблон
7. Опубликовать шаблон
8. Показать пользователей
9. Добавить пользователя
10. Найти пользователя
11. Создать документ
12. Показать документы
13. Отменить документ
0. Выход
"""


def show_categories(catalog: Catalog) -> None:
    """Вывести список категорий."""
    if not catalog.categories:
        print("Категорий нет")
    for category in catalog.categories:
        print(f"{category.id}. {category}")


def ask_add_category(catalog: Catalog) -> None:
    """Запросить название и добавить категорию."""
    name = input_text("Название категории: ")
    category = add_category(catalog.categories, name)
    save_catalog(catalog)
    print(f"Категория добавлена с ID {category.id}")


def print_templates(templates: list[Template]) -> None:
    """Вывести шаблоны и их статус публикации."""
    if not templates:
        print("Шаблоны не найдены")
    for template in templates:
        print(f"{template.id}. {template}")
        print(f"   {get_template_status(template.is_published)}")


def show_templates(catalog: Catalog) -> None:
    """Вывести все шаблоны, отсортированные по количеству полей."""
    print_templates(sort_templates(catalog.templates))


def ask_search_templates(catalog: Catalog) -> None:
    """Найти шаблоны по части названия."""
    query = input_text("Часть названия: ")
    print_templates(find_templates(catalog.templates, query))


def ask_filter_templates(catalog: Catalog) -> None:
    """Отобрать шаблоны по минимальному количеству полей."""
    min_fields = input_int("Минимум полей: ")
    result = filter_templates_by_fields(catalog.templates, min_fields)
    print_templates(result)


def ask_add_template(catalog: Catalog) -> None:
    """Запросить данные и добавить шаблон на доработке."""
    title = input_text("Название шаблона: ")
    category_id = input_int("ID категории: ")
    category = find_category(catalog.categories, category_id)
    if category is None:
        print("Категория с таким ID не найдена")
        return
    raw_fields = input_text("Поля через запятую: ")
    fields = [field.strip() for field in raw_fields.split(",")]
    template = add_template(catalog.templates, title, category, fields)
    save_catalog(catalog)
    print(f"Шаблон добавлен с ID {template.id}, он на доработке")


def ask_publish_template(catalog: Catalog) -> None:
    """Опубликовать шаблон по идентификатору."""
    template_id = input_int("ID шаблона: ")
    if publish_template(catalog.templates, template_id):
        save_catalog(catalog)
        print("Шаблон опубликован")
    else:
        print("Шаблон с таким ID не найден")


def print_users(users: list[User]) -> None:
    """Вывести список пользователей."""
    if not users:
        print("Пользователи не найдены")
    for user in users:
        print(f"{user.id}. {user}")


def show_users(catalog: Catalog) -> None:
    """Вывести всех пользователей."""
    print_users(catalog.users)


def ask_add_user(catalog: Catalog) -> None:
    """Запросить данные и добавить пользователя."""
    name = input_text("Имя: ")
    email = input_text("Email: ")
    try:
        user = add_user(catalog.users, name, email)
    except ValueError as error:
        print(error)
        return
    save_catalog(catalog)
    print(f"Пользователь добавлен с ID {user.id}")


def ask_find_user(catalog: Catalog) -> None:
    """Найти пользователей по имени или почте."""
    query = input_text("Имя или email: ")
    print_users(find_users(catalog.users, query))


def ask_create_document(catalog: Catalog) -> None:
    """Создать документ по опубликованному шаблону."""
    template_id = input_int("ID шаблона: ")
    user_id = input_int("ID пользователя: ")
    created_date = input_date("Дата (ДД.ММ.ГГГГ): ")
    template = find_template_by_id(catalog.templates, template_id)
    user = find_user_by_id(catalog.users, user_id)
    if template is None or user is None:
        print("Шаблон или пользователь с таким ID не найден")
        return
    document = create_document(
        catalog.documents,
        template,
        user,
        created_date,
    )
    if document is None:
        print(
            "Документ не создан: шаблон должен быть опубликован, "
            "а документа по нему на эту дату у пользователя ещё не быть"
        )
        return
    save_catalog(catalog)
    print(f"Документ создан: {document}")


def show_documents(catalog: Catalog) -> None:
    """Вывести все документы со статусом отмены."""
    if not catalog.documents:
        print("Документы не найдены")
    for document in catalog.documents:
        print(f"{document.id}. {document}")


def ask_cancel_document(catalog: Catalog) -> None:
    """Отменить документ по идентификатору."""
    document_id = input_int("ID документа: ")
    if cancel_document(catalog.documents, document_id):
        save_catalog(catalog)
        print("Документ отменён, запись сохранена в списке")
    else:
        print("Документ с таким ID не найден")


def main() -> None:
    """Точка запуска приложения: загрузка объектов и цикл меню."""
    try:
        catalog = load_catalog()
    except ValueError as error:
        print(error)
        return

    actions = {
        "1": lambda: show_categories(catalog),
        "2": lambda: ask_add_category(catalog),
        "3": lambda: show_templates(catalog),
        "4": lambda: ask_search_templates(catalog),
        "5": lambda: ask_filter_templates(catalog),
        "6": lambda: ask_add_template(catalog),
        "7": lambda: ask_publish_template(catalog),
        "8": lambda: show_users(catalog),
        "9": lambda: ask_add_user(catalog),
        "10": lambda: ask_find_user(catalog),
        "11": lambda: ask_create_document(catalog),
        "12": lambda: show_documents(catalog),
        "13": lambda: ask_cancel_document(catalog),
    }

    try:
        while True:
            print(MENU)
            choice = input("Выберите действие: ").strip()
            if choice == "0":
                print("До свидания!")
                break
            action = actions.get(choice)
            if action is None:
                print("Такого пункта меню нет")
                continue
            try:
                action()
            except OSError as error:
                print(f"Не удалось сохранить данные: {error}")
    except (EOFError, KeyboardInterrupt):
        print("\nРабота завершена")


if __name__ == "__main__":
    main()
