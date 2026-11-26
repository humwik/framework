from datetime import date

from categories import add_category, find_category
from documents import (
    cancel_document,
    create_document,
    format_document_title,
)
from storage import load_all, save_all
from templates import (
    add_template,
    filter_templates_by_fields,
    find_template_by_id,
    find_templates,
    get_template_status,
    publish_template,
    sort_templates,
)
from users import add_user, find_user_by_id, find_users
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


def show_categories(categories: list[dict]) -> None:
    """Вывести список категорий."""
    if not categories:
        print("Категорий нет")
    for category in categories:
        print(f"{category['id']}. {category['name']}")


def ask_add_category(data: dict[str, list[dict]]) -> None:
    """Запросить название и добавить категорию."""
    name = input_text("Название категории: ")
    category = add_category(data["categories"], name)
    save_all(data)
    print(f"Категория добавлена с ID {category['id']}")


def print_templates(templates: list[dict], categories: list[dict]) -> None:
    """Вывести шаблоны с категорией и статусом публикации."""
    if not templates:
        print("Шаблоны не найдены")
        return
    for template in templates:
        category = find_category(categories, template["category_id"])
        category_name = category["name"] if category else "Без категории"
        print(
            f"{template['id']}. {template['title']} | "
            f"полей: {len(template['fields'])} | {category_name}"
        )
        print(f"   {get_template_status(template['is_published'])}")


def show_templates(data: dict[str, list[dict]]) -> None:
    """Вывести все шаблоны, отсортированные по количеству полей."""
    templates = sort_templates(data["templates"])
    print_templates(templates, data["categories"])


def ask_search_templates(data: dict[str, list[dict]]) -> None:
    """Найти шаблоны по части названия."""
    query = input_text("Часть названия: ")
    found = find_templates(data["templates"], query)
    print_templates(found, data["categories"])


def ask_filter_templates(data: dict[str, list[dict]]) -> None:
    """Отобрать шаблоны по минимальному количеству полей."""
    min_fields = input_int("Минимум полей: ")
    result = filter_templates_by_fields(data["templates"], min_fields)
    print_templates(result, data["categories"])


def ask_add_template(data: dict[str, list[dict]]) -> None:
    """Запросить данные и добавить шаблон на доработке."""
    title = input_text("Название шаблона: ")
    category_id = input_int("ID категории: ")
    if find_category(data["categories"], category_id) is None:
        print("Категория с таким ID не найдена")
        return
    raw_fields = input_text("Поля через запятую: ")
    fields = [field.strip() for field in raw_fields.split(",")]
    template = add_template(data["templates"], title, category_id, fields)
    save_all(data)
    print(f"Шаблон добавлен с ID {template['id']}, он на доработке")


def ask_publish_template(data: dict[str, list[dict]]) -> None:
    """Опубликовать шаблон по идентификатору."""
    template_id = input_int("ID шаблона: ")
    if publish_template(data["templates"], template_id):
        save_all(data)
        print("Шаблон опубликован")
    else:
        print("Шаблон с таким ID не найден")


def print_users(users: list[dict]) -> None:
    """Вывести список пользователей."""
    if not users:
        print("Пользователи не найдены")
    for user in users:
        print(f"{user['id']}. {user['name']} <{user['email']}>")


def show_users(data: dict[str, list[dict]]) -> None:
    """Вывести всех пользователей."""
    print_users(data["users"])


def ask_add_user(data: dict[str, list[dict]]) -> None:
    """Запросить данные и добавить пользователя."""
    name = input_text("Имя: ")
    email = input_text("Email: ")
    try:
        user = add_user(data["users"], name, email)
    except ValueError as error:
        print(error)
        return
    save_all(data)
    print(f"Пользователь добавлен с ID {user['id']}")


def ask_find_user(data: dict[str, list[dict]]) -> None:
    """Найти пользователей по имени или почте."""
    query = input_text("Имя или email: ")
    print_users(find_users(data["users"], query))


def ask_create_document(data: dict[str, list[dict]]) -> None:
    """Создать документ по опубликованному шаблону."""
    template_id = input_int("ID шаблона: ")
    user_id = input_int("ID пользователя: ")
    created_date = input_date("Дата (ДД.ММ.ГГГГ): ")
    document = create_document(
        data["documents"],
        data["templates"],
        data["users"],
        template_id,
        user_id,
        created_date,
    )
    if document is None:
        print(
            "Документ не создан: шаблон должен быть опубликован, "
            "пользователь существовать, а документа на эту дату ещё не быть"
        )
        return
    save_all(data)
    template = find_template_by_id(data["templates"], template_id)
    title = format_document_title(template["title"], created_date)
    print(f"Документ создан: {title}")


def show_documents(data: dict[str, list[dict]]) -> None:
    """Вывести все документы с шаблоном и автором."""
    if not data["documents"]:
        print("Документы не найдены")
        return
    for document in data["documents"]:
        template = find_template_by_id(
            data["templates"], document["template_id"]
        )
        user = find_user_by_id(data["users"], document["user_id"])
        template_title = template["title"] if template else "Шаблон удалён"
        user_name = user["name"] if user else "Пользователь удалён"
        created_date = date.fromisoformat(document["created_date"])
        title = format_document_title(template_title, created_date)
        print(f"{document['id']}. {title} | автор: {user_name}")


def ask_cancel_document(data: dict[str, list[dict]]) -> None:
    """Отменить документ по идентификатору."""
    document_id = input_int("ID документа: ")
    if cancel_document(data["documents"], document_id):
        save_all(data)
        print("Документ отменён")
    else:
        print("Документ с таким ID не найден")


def main() -> None:
    """Точка запуска приложения: загрузка данных и цикл меню."""
    try:
        data = load_all()
    except ValueError as error:
        print(error)
        return

    actions = {
        "1": lambda: show_categories(data["categories"]),
        "2": lambda: ask_add_category(data),
        "3": lambda: show_templates(data),
        "4": lambda: ask_search_templates(data),
        "5": lambda: ask_filter_templates(data),
        "6": lambda: ask_add_template(data),
        "7": lambda: ask_publish_template(data),
        "8": lambda: show_users(data),
        "9": lambda: ask_add_user(data),
        "10": lambda: ask_find_user(data),
        "11": lambda: ask_create_document(data),
        "12": lambda: show_documents(data),
        "13": lambda: ask_cancel_document(data),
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
