"""Базовый класс всех страниц Demo Web Shop (Page Object Model).

Здесь:
  * общие действия с элементами с явными ожиданиями: дождаться, кликнуть,
    ввести текст, прочитать текст, проверить видимость;
  * шапка сайта (header) - она одинаковая на КАЖДОЙ странице, поэтому её
    локаторы и методы живут в базовом классе: ссылки Register / Log in /
    Log out, email вошедшего пользователя и корзина (Shopping cart) с числом товаров.

Конкретные страницы (LoginPage, RegistrationPage, ProductPage, CartPage) наследуются от BasePage
и не повторяют код ожиданий. Проверок (assert) здесь нет - они в тестах.
"""
# By - стратегии поиска: By.ID, By.CSS_SELECTOR, By.XPATH...
from selenium.webdriver.common.by import By
# Исключение, которое бросает WebDriverWait, если условие не выполнилось за таймаут
from selenium.common.exceptions import TimeoutException
# Готовые условия ожидания: элемент виден, кликабелен, URL содержит... и т.д.
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    # Адрес сайта - в одном месте для всех страниц
    BASE_URL = "https://demowebshop.tricentis.com"
    # Таймаут явных ожиданий в секундах
    TIMEOUT = 15

    # --- Локаторы шапки (header) ---
    # <a class="ico-register" href="/register">Register</a> - видна гостю
    REGISTER_LINK = (By.CSS_SELECTOR, "a.ico-register")
    # <a class="ico-login" href="/login">Log in</a> - видна гостю
    LOGIN_LINK = (By.CSS_SELECTOR, "a.ico-login")
    # <a class="ico-logout" href="/logout">Log out</a> - видна ТОЛЬКО вошедшему
    # пользователю, поэтому это главный признак успешной авторизации
    LOGOUT_LINK = (By.CSS_SELECTOR, "a.ico-logout")
    # <a class="account" href="/customer/info">user@example.com</a> - email
    # вошедшего пользователя. Класс "account" есть и у ссылок в подвале,
    # поэтому ограничиваем поиск блоком шапки div.header-links
    ACCOUNT_LINK = (By.CSS_SELECTOR, "div.header-links a.account")
    # <a class="ico-cart" href="/cart"><span class="cart-label">Shopping cart</span>
    #   <span class="cart-qty">(0)</span></a> - корзина в шапке (HW 10.12.2026).
    # Есть и у гостя: корзина гостя хранится на сервере и привязана к cookie
    CART_LINK = (By.CSS_SELECTOR, "div.header-links a.ico-cart")
    # Количество товаров в корзине в виде текста "(N)"; после AJAX-добавления
    # товара сайт сам обновляет это число без перезагрузки страницы
    CART_QTY = (By.CSS_SELECTOR, "div.header-links span.cart-qty")

    def __init__(self, driver):
        # driver создаёт фикстура в conftest.py, страница его только использует
        self.driver = driver
        self.wait = WebDriverWait(driver, self.TIMEOUT)

    # ------------------------------------------------------------------
    # Общие действия с элементами
    # ------------------------------------------------------------------
    def open_path(self, path):
        """Открыть страницу сайта по относительному пути, например "/login"."""
        # get() ждёт загрузки документа (document.readyState == "complete")
        self.driver.get(self.BASE_URL + path)

    def find_visible(self, locator):
        # locator - кортеж (By.*, "значение"); в EC.* он передаётся БЕЗ звёздочки
        return self.wait.until(
            EC.visibility_of_element_located(locator),
            message=f"Элемент не появился на странице: {locator}",
        )

    def click(self, locator):
        # element_to_be_clickable = элемент виден И включён (не disabled)
        self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f"Элемент не стал кликабельным: {locator}",
        ).click()

    def type_text(self, locator, text):
        element = self.find_visible(locator)
        # clear() - на случай, если браузер что-то подставил в поле (автозаполнение)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        # .text возвращает видимый текст элемента без пробелов по краям
        return self.find_visible(locator).text

    def is_displayed(self, locator):
        """True, если элемент появился за таймаут, иначе False (без исключения).

        Так assert с понятным сообщением остаётся в тесте, а не в странице.
        """
        try:
            return self.find_visible(locator).is_displayed()
        except TimeoutException:
            return False

    def is_element_present(self, locator):
        """Мгновенная проверка "элемент есть на странице" - БЕЗ ожидания.

        find_elements возвращает пустой список, а не исключение. Нужна, чтобы
        проверить ОТСУТСТВИЕ элемента и не ждать зря весь таймаут.
        Звёздочка * распаковывает кортеж (By.X, "value") в два аргумента.
        """
        return len(self.driver.find_elements(*locator)) > 0

    # ------------------------------------------------------------------
    # Действия с шапкой сайта (доступны на любой странице)
    # ------------------------------------------------------------------
    def is_logout_displayed(self):
        return self.is_displayed(self.LOGOUT_LINK)

    def get_account_email(self):
        """Email вошедшего пользователя из шапки."""
        return self.get_text(self.ACCOUNT_LINK)

    def get_cart_quantity(self):
        """Число товаров в корзине из шапки: "(2)" -> 2 (HW 10.12.2026)."""
        # strip("()") убирает скобки по краям строки, int() превращает "2" в 2
        return int(self.get_text(self.CART_QTY).strip("()"))

    def open_cart_from_header(self):
        """Перейти в корзину по ссылке "Shopping cart" в шапке."""
        self.click(self.CART_LINK)
        self.wait.until(EC.url_contains("/cart"), message="Не открылся URL /cart")

    def logout(self):
        """Нажать "Log out" и дождаться, что снова появилась ссылка "Log in"."""
        self.click(self.LOGOUT_LINK)
        self.find_visible(self.LOGIN_LINK)
