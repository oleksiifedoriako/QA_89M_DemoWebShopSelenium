"""HW 07.12.2026 - позитивный тест регистрации на Demo Web Shop.

Запуск:
    python -m pytest tests/test_registration.py -v
"""
from pages.registration_page import RegistrationPage


def test_registration_positive(driver, new_user):
    registration_page = RegistrationPage(driver)

    registration_page.open()
    registration_page.register(new_user)

    # 1) Сообщение об успехе на странице /registerresult/1
    assert registration_page.get_result_message() == "Your registration completed"
    # 2) Пользователь сразу залогинен: в шапке ссылка "Log out"...
    assert registration_page.is_logout_displayed(), "Нет ссылки Log out после регистрации"
    # 3) ...и email именно этого пользователя
    assert registration_page.get_account_email() == new_user.email
