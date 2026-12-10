"""Page Object страницы товара Demo Web Shop (HW 10.12.2026).

Пример адреса: https://demowebshop.tricentis.com/141-inch-laptop
У каждого товара своя страница, но разметка у всех одинаковая, поэтому
один класс ProductPage работает для любого товара: адрес передаётся в open().

Страница знает, ГДЕ элементы (локаторы) и ЧТО с ними можно делать (методы).
Проверок (assert) здесь нет: они в тестах tests/test_cart.py.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ProductPage(BasePage):
    # --- Локаторы карточки товара ---
    # Название: <div class="product-name"><h1 itemprop="name">14.1-inch Laptop</h1>
    # Берём h1 внутри div.product-name - на странице есть и другие заголовки
    PRODUCT_NAME = (By.CSS_SELECTOR, "div.product-name h1")
    # Кнопка: <input type="button" id="add-to-cart-button-31"
    #          class="button-1 add-to-cart-button" value="Add to cart">
    # id содержит номер товара (31, 13, ...) и у каждого товара свой, поэтому
    # ищем по общему классу add-to-cart-button - он одинаковый для всех товаров.
    # Блок "Customers who bought this item also bought" содержит кнопки с ДРУГИМ
    # классом (product-box-add-to-cart-button), их этот локатор не задевает
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "input.add-to-cart-button")
    # Всплывающая зелёная полоса сверху после AJAX-запроса:
    # <div id="bar-notification" class="bar-notification success">
    #   <p class="content">The product has been added to your <a href="/cart">shopping cart</a></p>
    NOTIFICATION = (By.CSS_SELECTOR, "#bar-notification p.content")
    # Крестик закрытия этой полосы: <span class="close" title="Close">
    NOTIFICATION_CLOSE = (By.CSS_SELECTOR, "#bar-notification span.close")

    # Текст успешного добавления (фрагмент; "shopping cart" - это ссылка внутри <p>)
    ADDED_MESSAGE = "The product has been added to your"

    def open(self, product):
        """Открыть страницу товара и дождаться его названия.

        product - объект Product из utils/test_data.py (name, path).
        """
        self.open_path(product.path)
        # Ждём не просто h1, а h1 с нужным текстом: так мы уверены,
        # что открыли страницу именно этого товара
        self.wait.until(
            EC.text_to_be_present_in_element(self.PRODUCT_NAME, product.name),
            message=f"Не открылась страница товара '{product.name}'",
        )

    def get_product_name(self):
        return self.get_text(self.PRODUCT_NAME)

    def click_add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)

    def get_notification_text(self):
        return self.get_text(self.NOTIFICATION)

    def add_to_cart(self):
        """Нажать "Add to cart" и дождаться, что товар реально попал в корзину.

        Кнопка отправляет AJAX-запрос: страница НЕ перезагружается, поэтому
        driver.get()/click() не ждут ответа сервера. Без явного ожидания тест
        мог бы перейти в корзину раньше, чем сервер сохранит товар.
        Ждём два признака:
          1) зелёное сообщение "The product has been added to your shopping cart";
          2) счётчик корзины в шапке вырос на 1 (метод из BasePage).
        """
        quantity_before = self.get_cart_quantity()
        self.click_add_to_cart()
        self.wait.until(
            EC.text_to_be_present_in_element(self.NOTIFICATION, self.ADDED_MESSAGE),
            message="Не появилось сообщение о добавлении товара в корзину",
        )
        # lambda - короткая функция-условие. WebDriverWait вызывает её каждые
        # 0.5 с, передавая driver, пока она не вернёт True (или не выйдет таймаут).
        # Это и есть замена time.sleep(): ждём ровно столько, сколько нужно
        self.wait.until(
            lambda driver: self.get_cart_quantity() == quantity_before + 1,
            message="Счётчик корзины в шапке не увеличился",
        )
        self.close_notification()

    def close_notification(self):
        """Закрыть зелёную полосу сообщения и дождаться, что она исчезла.

        Полоса фиксирована вверху окна и перекрывает шапку, в том числе ссылку
        "Shopping cart". Клик по перекрытой ссылке дал бы
        ElementClickInterceptedException, поэтому полосу закрываем.
        """
        self.click(self.NOTIFICATION_CLOSE)
        self.wait.until(
            EC.invisibility_of_element_located(self.NOTIFICATION),
            message="Сообщение о добавлении товара не закрылось",
        )
