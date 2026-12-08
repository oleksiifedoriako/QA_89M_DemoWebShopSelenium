"""Общие фикстуры pytest: браузер и тестовые пользователи (HW 07.12.2026)."""
import os

import pytest
from selenium import webdriver

from pages.registration_page import RegistrationPage
from utils.test_data import User, generate_user


@pytest.fixture
def driver():
    """Браузер Chrome: до yield - подготовка, после - закрытие.

    HEADLESS=1 в переменных окружения - запуск без окна (удобно для CI).
    """
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")
        # В headless окно маленькое - задаём десктопный размер явно
        options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    try:
        if os.getenv("HEADLESS") != "1":
            driver.maximize_window()
        yield driver
    finally:
        # Выполнится, даже если тест упал
        driver.quit()


@pytest.fixture
def new_user():
    """Свежие сгенерированные данные (пользователь ещё НЕ зарегистрирован)."""
    return generate_user()


@pytest.fixture
def registered_user(driver, new_user):
    """Готовый пользователь для теста входа.

    Вариант 1: заданы DEMOWEBSHOP_EMAIL и DEMOWEBSHOP_PASSWORD - берём их
    (своя учётка; в коде её хранить нельзя, репозиторий публичный).
    Вариант 2 (по умолчанию): регистрируем нового пользователя через
    RegistrationPage и выходим (Log out). Тест входа самодостаточен и
    не зависит от чужих учёток и от порядка запуска тестов.
    """
    email = os.getenv("DEMOWEBSHOP_EMAIL")
    password = os.getenv("DEMOWEBSHOP_PASSWORD")
    if email and password:
        return User(gender="", first_name="", last_name="", email=email, password=password)

    registration_page = RegistrationPage(driver)
    registration_page.open()
    registration_page.register(new_user)
    # Сразу после регистрации сайт логинит пользователя - выходим,
    # чтобы тест входа начинался с состояния "гость"
    registration_page.get_result_message()
    registration_page.logout()
    return new_user
