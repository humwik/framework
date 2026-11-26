from utils import next_id


def add_user(users: list[dict], name: str, email: str) -> dict:
    """Добавить пользователя. При некорректной почте вызывает ValueError."""
    if "@" not in email:
        raise ValueError("Некорректный адрес электронной почты")
    user = {"id": next_id(users), "name": name, "email": email}
    users.append(user)
    return user


def find_user_by_id(users: list[dict], user_id: int) -> dict | None:
    """Найти пользователя по идентификатору или вернуть None."""
    return next((user for user in users if user["id"] == user_id), None)


def find_users(users: list[dict], query: str) -> list[dict]:
    """Найти пользователей по части имени или адреса почты."""
    query = query.lower()
    return [
        user for user in users
        if query in user["name"].lower() or query in user["email"].lower()
    ]
