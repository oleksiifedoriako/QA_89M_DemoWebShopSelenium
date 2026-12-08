"""HW 07.12.2026 - позитивный тест входа на Demo Web Shop.

Пользователя готовит фикстура registered_user (conftest.py): регистрирует
нового через RegistrationPage и выходит, либо берёт учётку из переменных
окружения DEMOWEBSHOP_EMAIL / DEMOWEBSHOP_PASSWORD.

Запуск:
    python -m pytest tests/test_login.py -v
"""
from pages.login_page import LoginPage


def test_login_positive(driver, registered_user):
    login_page = LoginPage(driver)

    login_page.open()
    # Перед входом пользователь - гость: ссылки Log out нет
    assert not login_page.is_element_present(login_page.LOGOUT_LINK)

    login_page.login(registered_user.email, registered_user.password)

    # Главная проверка задания: после входа отображается "Log out"
    assert login_page.is_logout_displayed(), "Ссылка Log out не отображается после входа"
    # Дополнительно: в шапке email того, кто вошёл
    assert login_page.get_account_email() == registered_user.email
