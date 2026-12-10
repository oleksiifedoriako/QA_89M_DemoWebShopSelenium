"""Генератор тестовых данных.

Каждый запуск - новый пользователь: email уникален за счёт метки времени,
поэтому регистрацию можно запускать сколько угодно раз
(повторная регистрация того же email даёт ошибку "The specified email already exists").

Данные вымышленные. Домен example.com зарезервирован для примеров (RFC 2606),
письма на него никуда не уходят.
"""
import secrets
import time
from dataclasses import dataclass


@dataclass
class User:
    gender: str  # "M" или "F"
    first_name: str
    last_name: str
    email: str
    password: str


def generate_user():
    # Метка времени в миллисекундах + 4 случайных символа -
    # уникально даже при двух запусках в одну секунду
    stamp = f"{int(time.time() * 1000)}{secrets.token_hex(2)}"
    return User(
        gender="M",
        first_name="Test",
        last_name="Student",
        email=f"qa89m_{stamp}@example.com",
        # Сайт требует минимум 6 символов. Пароль случайный и одноразовый:
        # он живёт только в памяти во время теста
        password="Qa89m_" + secrets.token_hex(4),
    )


# ----------------------------------------------------------------------
# Товары для тестов корзины (HW 10.12.2026)
# ----------------------------------------------------------------------
@dataclass(frozen=True)
class Product:
    """Товар Demo Web Shop: точное название (как на сайте) и адрес страницы.

    frozen=True - объект нельзя случайно изменить в тесте (это константа).
    """
    name: str
    path: str


# Простые товары без обязательных опций (цвет, размер, процессор...):
# у них кнопка "Add to cart" сразу кладёт товар в корзину.
LAPTOP = Product(name="14.1-inch Laptop", path="/141-inch-laptop")
BOOK = Product(name="Computing and Internet", path="/computing-and-internet")
