"""HW 10.12.2026 - позитивные тесты корзины Demo Web Shop (Page Object Model).

1) test_add_product_to_cart - добавить товар и проверить, что в корзине
   именно он.
2) test_remove_product_from_cart - удалить товар и проверить, что его нет.
   Предусловие (товары уже в корзине) готовит фикстура cart_with_products
   из conftest.py, поэтому тест НЕ зависит от теста добавления.

Тесты работают от имени гостя: на Demo Web Shop корзина есть и без входа.
Каждый тест получает свой браузер - значит, свою пустую корзину.

Запуск:
    python -m pytest tests/test_cart.py -v
"""
from pages.cart_page import CartPage
from pages.product_page import ProductPage
from utils.test_data import BOOK, LAPTOP


def test_add_product_to_cart(driver):
    product_page = ProductPage(driver)
    product_page.open(LAPTOP)
    # До добавления корзина нового браузера пуста
    assert product_page.get_cart_quantity() == 0

    product_page.add_to_cart()

    # Счётчик в шапке: ровно 1 товар
    assert product_page.get_cart_quantity() == 1

    # Переходим в корзину по ссылке в шапке, как пользователь
    product_page.open_cart_from_header()
    cart_page = CartPage(driver)

    # Главная проверка задания: в корзине отображается ИМЕННО добавленный
    # товар. Сравниваем весь список, а не "есть ли там что-то": так тест
    # поймает и чужой товар, и лишнюю копию
    assert cart_page.get_product_names() == [LAPTOP.name]


def test_remove_product_from_cart(cart_with_products):
    # Фикстура вернула открытую корзину, где лежат LAPTOP и BOOK
    cart_page = cart_with_products

    cart_page.remove_product(LAPTOP.name)

    # Главная проверка задания: удалённого товара в корзине нет
    assert not cart_page.is_product_in_cart(LAPTOP.name), "Удалённый товар остался в корзине"
    # Удалился только он: второй товар на месте (удаление не "чистит всё подряд")
    assert cart_page.get_product_names() == [BOOK.name]
    # Счётчик в шапке тоже уменьшился
    assert cart_page.get_cart_quantity() == 1
