"""Page Object страницы входа Demo Web Shop (HW 07.12.2026).

Адрес: https://demowebshop.tricentis.com/login
Страница знает, ГДЕ элементы (локаторы) и ЧТО с ними можно делать (методы).
Проверок (assert) здесь нет: они находятся в тесте tests/test_login.py.
Ссылка "Log out" и email в шапке описаны в BasePage - шапка общая для всех страниц.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class LoginPage(BasePage):
    PATH = "/login"

    # --- Локаторы формы "Returning Customer" ---
    # Заголовок: <div class="page-title"><h1>Welcome, Please Sign In!</h1></div>
    PAGE_TITLE = (By.CSS_SELECTOR, "div.page-title h1")
    # <input id="Email" name="Email" class="email">
    EMAIL_INPUT = (By.ID, "Email")
    # <input id="Password" name="Password" type="password" class="password">
    PASSWORD_INPUT = (By.ID, "Password")
    # <input id="RememberMe" type="checkbox"> - в задании не нужен, описан для полноты
    REMEMBER_ME_CHECKBOX = (By.ID, "RememberMe")
    # Кнопка: <input class="button-1 login-button" type="submit" value="Log in">
    # id у неё нет; класс login-button уникален на странице
    LOGIN_BUTTON = (By.CSS_SELECTOR, "input.login-button")
    # Блок ошибки при неверных данных:
    # <div class="validation-summary-errors"><span>Login was unsuccessful...</span>
    ERROR_MESSAGE = (By.CSS_SELECTOR, "div.validation-summary-errors")

    def open(self):
        """Открыть страницу входа по ссылке "Log in" в шапке."""
        # Начинаем с главной и кликаем по ссылке, как реальный пользователь
        self.open_path("/")
        self.click(self.LOGIN_LINK)
        self.wait.until(EC.url_contains(self.PATH), message="Не открылся URL /login")
        self.wait.until(
            EC.text_to_be_present_in_element(self.PAGE_TITLE, "Sign In"),
            message="Нет заголовка 'Welcome, Please Sign In!'",
        )

    def enter_email(self, email):
        self.type_text(self.EMAIL_INPUT, email)

    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)

    def submit(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, email, password):
        """Весь сценарий входа: заполнить форму и отправить её."""
        self.enter_email(email)
        self.enter_password(password)
        self.submit()
