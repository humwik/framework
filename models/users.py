from utils import next_id


class User:
    """Сотрудник, который создаёт документы."""

    def __init__(self, user_id: int, name: str, email: str) -> None:
        self.id = user_id
        self.name = name
        self.email = email

    @staticmethod
    def is_valid_email(email: str) -> bool:
        """Проверить, похож ли текст на адрес электронной почты."""
        local_part, _, domain = email.partition("@")
        return bool(local_part) and "." in domain

    @classmethod
    def from_data(cls, data: dict) -> "User":
        """Создать пользователя из записи JSON."""
        return cls(data["id"], data["name"], data["email"])

    def __str__(self) -> str:
        return f"{self.name} <{self.email}>"


def add_user(users: list[User], name: str, email: str) -> User:
    """Добавить пользователя. При некорректной почте вызывает ValueError."""
    if not User.is_valid_email(email):
        raise ValueError("Некорректный адрес электронной почты")
    user = User(next_id(item.id for item in users), name, email)
    users.append(user)
    return user


def find_user_by_id(users: list[User], user_id: int) -> User | None:
    """Найти пользователя по идентификатору или вернуть None."""
    return next((user for user in users if user.id == user_id), None)


def find_users(users: list[User], query: str) -> list[User]:
    """Найти пользователей по части имени или адреса почты."""
    query = query.lower()
    return [
        user for user in users
        if query in user.name.lower() or query in user.email.lower()
    ]
