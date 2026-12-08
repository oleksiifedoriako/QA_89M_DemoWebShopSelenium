"""Page Object страницы регистрации Demo Web Shop (HW 07.12.2026).

Адрес: https://demowebshop.tricentis.com/register
Страница знает, ГДЕ элементы (локаторы) и ЧТО с ними можно делать (методы).
Проверок (assert) здесь нет: они находятся в тесте tests/test_registration.py.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class RegistrationPage(BasePage):
    PATH = "/register"

    # --- Локаторы формы "Register": кортежи (стратегия, значение) ---
    # Заголовок страницы: <div class="page-title"><h1>Register</h1></div>
    PAGE_TITLE = (By.CSS_SELECTOR, "div.page-title h1")
    # Радиокнопки пола: <input id="gender-male" type="radio" name="Gender" value="M">
    # У всех полей формы есть уникальный id - это самый надёжный локатор
    GENDER_MALE = (By.ID, "gender-male")
    GENDER_FEMALE = (By.ID, "gender-female")
    # <input id="FirstName" name="FirstName" type="text">
    FIRST_NAME_INPUT = (By.ID, "FirstName")
    LAST_NAME_INPUT = (By.ID, "LastName")
    EMAIL_INPUT = (By.ID, "Email")
    PASSWORD_INPUT = (By.ID, "Password")
    CONFIRM_PASSWORD_INPUT = (By.ID, "ConfirmPassword")
    # Кнопка отправки: <input id="register-button" type="submit" value="Register">
    REGISTER_BUTTON = (By.ID, "register-button")

    # --- Локаторы страницы результата (/registerresult/1) ---
    # <div class="result">Your registration completed</div>
    RESULT_MESSAGE = (By.CSS_SELECTOR, "div.page-body div.result")
    # <input class="button-1 register-continue-button" type="button" value="Continue">
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "input.register-continue-button")

    def open(self):
        """Открыть страницу регистрации и дождаться заголовка "Register"."""
        self.open_path(self.PATH)
        self.wait.until(
            EC.text_to_be_present_in_element(self.PAGE_TITLE, "Register"),
            message="Не открылась страница Register",
        )

    def select_gender(self, gender):
        """gender: "M" - мужской, "F" - женский."""
        self.click(self.GENDER_MALE if gender == "M" else self.GENDER_FEMALE)

    def enter_first_name(self, first_name):
        self.type_text(self.FIRST_NAME_INPUT, first_name)

    def enter_last_name(self, last_name):
        self.type_text(self.LAST_NAME_INPUT, last_name)

    def enter_email(self, email):
        self.type_text(self.EMAIL_INPUT, email)

    def enter_password(self, password):
        # Пароль вводится дважды: в Password и в Confirm password
        self.type_text(self.PASSWORD_INPUT, password)
        self.type_text(self.CONFIRM_PASSWORD_INPUT, password)

    def submit(self):
        self.click(self.REGISTER_BUTTON)

    def register(self, user):
        """Весь сценарий регистрации: заполнить форму и отправить её.

        user - объект User из utils/test_data.py (gender, first_name,
        last_name, email, password).
        """
        self.select_gender(user.gender)
        self.enter_first_name(user.first_name)
        self.enter_last_name(user.last_name)
        self.enter_email(user.email)
        self.enter_password(user.password)
        self.submit()

    def get_result_message(self):
        """Текст на странице результата, например "Your registration completed"."""
        # После submit сервер перенаправляет на /registerresult/1 -
        # ждём смены URL, а потом уже читаем текст
        self.wait.until(
            EC.url_contains("/registerresult"),
            message="Не открылась страница результата регистрации",
        )
        return self.get_text(self.RESULT_MESSAGE)

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)
