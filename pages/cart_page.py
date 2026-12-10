"""Page Object страницы корзины Demo Web Shop (HW 10.12.2026).

Адрес: https://demowebshop.tricentis.com/cart
Корзина - таблица: одна строка <tr class="cart-item-row"> на каждый товар.
Удаление на этом сайте делается в два шага, как у реального пользователя:
  1) отметить чекбокс "Remove" в строке товара;
  2) нажать кнопку "Update shopping cart" - страница перезагрузится уже без товара.

Проверок (assert) здесь нет: методы возвращают данные (список названий,
True/False), а тест tests/test_cart.py решает, верны ли они.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    PATH = "/cart"

    # --- Локаторы ---
    # Заголовок: <div class="page-title"><h1>Shopping cart</h1></div>
    PAGE_TITLE = (By.CSS_SELECTOR, "div.page-title h1")
    # Название товара в строке корзины:
    # <td class="product"><a href="/141-inch-laptop" class="product-name">14.1-inch Laptop</a>
    # Ограничиваем таблицей table.cart, чтобы не зацепить ссылки вне корзины
    PRODUCT_NAMES = (By.CSS_SELECTOR, "table.cart tr.cart-item-row a.product-name")
    # Кнопка "Update shopping cart": <input type="submit" name="updatecart" class="button-2 update-cart-button">
    UPDATE_CART_BUTTON = (By.NAME, "updatecart")
    # Блок под заголовком. Если корзина пуста, в нём только текст
    # "Your Shopping Cart is empty!"; если нет - форма с таблицей товаров
    ORDER_SUMMARY = (By.CSS_SELECTOR, "div.order-summary-content")

    EMPTY_CART_MESSAGE = "Your Shopping Cart is empty!"

    # --- Локаторы, зависящие от товара (строятся методами) ---
    @staticmethod
    def _row_locator(product_name):
        """Строка таблицы корзины, в которой есть ссылка с названием товара.

        XPath читается так: "строка tr с классом cart-item-row, внутри которой
        (.//) есть ссылка a с классом product-name и текстом = product_name".
        CSS так не умеет: он не ищет по тексту и не поднимается к родителю,
        поэтому здесь XPath удобнее.
        """
        return (
            By.XPATH,
            "//tr[contains(@class, 'cart-item-row')]"
            f"[.//a[@class='product-name' and normalize-space()='{product_name}']]",
        )

    def open(self):
        """Открыть корзину по прямому адресу и дождаться заголовка."""
        self.open_path(self.PATH)
        self.wait.until(
            EC.text_to_be_present_in_element(self.PAGE_TITLE, "Shopping cart"),
            message="Не открылась страница Shopping cart",
        )

    def get_product_names(self):
        """Список названий всех товаров в корзине (пустой список, если корзина пуста).

        find_elements (во множественном числе) не бросает исключение, а
        возвращает [], поэтому метод подходит и для пустой корзины.
        """
        return [element.text for element in self.driver.find_elements(*self.PRODUCT_NAMES)]

    def is_product_in_cart(self, product_name):
        # Мгновенная проверка без ожидания - метод BasePage
        return self.is_element_present(self._row_locator(product_name))

    def is_empty(self):
        """True, если на странице текст "Your Shopping Cart is empty!"."""
        return self.EMPTY_CART_MESSAGE in self.get_text(self.ORDER_SUMMARY)

    def remove_product(self, product_name):
        """Удалить товар из корзины: чекбокс Remove + кнопка Update shopping cart."""
        # Находим строку товара (с ожиданием видимости - метод BasePage)
        row = self.find_visible(self._row_locator(product_name))
        # Чекбокс ищем ВНУТРИ строки: row.find_element ищет только среди потомков row.
        # <input type="checkbox" name="removefromcart" value="5361942">
        # value - id строки корзины, он меняется при каждом запуске, поэтому
        # привязываемся к строке товара, а не к value
        checkbox = row.find_element(By.NAME, "removefromcart")
        if not checkbox.is_selected():
            checkbox.click()
        self.click(self.UPDATE_CART_BUTTON)
        # После нажатия форма отправляется и страница перезагружается.
        # staleness_of ждёт, пока старый элемент row "отсоединится" от DOM -
        # это надёжный признак, что загрузилась НОВАЯ версия страницы.
        # Без этого ожидания проверка могла бы увидеть ещё старую страницу
        self.wait.until(
            EC.staleness_of(row),
            message="Страница корзины не обновилась после Update shopping cart",
        )
        # И дожидаемся, что новая страница отрисовалась (есть заголовок)
        self.find_visible(self.PAGE_TITLE)
