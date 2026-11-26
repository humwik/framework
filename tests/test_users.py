import pytest

from models import User
from models.users import add_user


def test_user_creation_and_str():
    user = User(1, "Иванова Мария", "ivanova@example.com")
    assert user.id == 1
    assert str(user) == "Иванова Мария <ivanova@example.com>"


def test_user_from_data():
    data = {"id": 2, "name": "Петров Алексей", "email": "petrov@example.com"}
    user = User.from_data(data)
    assert user.name == "Петров Алексей"
    assert user.email == "petrov@example.com"


def test_add_user_rejects_invalid_email():
    users: list[User] = []
    with pytest.raises(ValueError):
        add_user(users, "Тест", "bad")
    assert users == []
