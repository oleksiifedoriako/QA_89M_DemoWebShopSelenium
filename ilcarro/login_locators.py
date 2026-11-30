"""HW 30.11.2026 - IlCarro: локаторы сценария входа в аккаунт (Log in)

Задание: открыть сайт IlCarro, вручную пройти сценарий входа и записать
локаторы элементов, с которыми взаимодействуем на каждом шаге:
название элемента, стратегия поиска и значение локатора.

Скрипт НЕ входит в аккаунт (логин/пароль не вводятся и форма не отправляется).
Он только проверяет, что локаторы шагов 1-5 находят нужные элементы:
  1) ссылка "Log in" в шапке;
  2) заголовок страницы входа "Log in";
  3) поле Email;
  4) поле Password;
  5) кнопка "Y'alla!" (пока поля пустые - она disabled).
Локаторы шагов 6-8 (диалог "Logged in success", кнопка "Ok", ссылка "Logout")
появляются только ПОСЛЕ успешного входа, поэтому они записаны константами
и проверяются вручную (см. homework/HW_30.11.2026.md).

Запуск:  python ilcarro/login_locators.py
"""
# webdriver - модуль для управления браузером
from selenium import webdriver
# By - стратегии поиска: By.ID, By.CSS_SELECTOR, By.XPATH...
from selenium.webdriver.common.by import By
# Явные ожидания: ждём выполнения условия, а не "спим" фиксированное время
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# Исключение, которое бросает WebDriverWait, если условие не выполнилось за таймаут
from selenium.common.exceptions import TimeoutException

# ----------------------------------------------------------------------
# Адреса сайта
# ----------------------------------------------------------------------
# Основной адрес IlCarro. На 30.11.2026 он отвечал "509 Quota Exceeded"
# (у бесплатного хостинга Firebase закончилась квота), поэтому есть
# запасной адрес - копия того же приложения.
SITE_URLS = [
    "https://ilcarro.web.app/",
    "https://ilcarro-1578153671498.web.app/",
]

# ----------------------------------------------------------------------
# Локаторы - кортежи (стратегия, значение).
# Хранить их отдельно от кода теста удобно: при изменении вёрстки
# правится одна строка, а в следующих уроках они перейдут в Page Object.
# ----------------------------------------------------------------------

# Шаг 1. Ссылка "Log in" в шапке: <a class="navigation-link" href="/login?url=undefined">
# id у неё нет. href начинается с "/login" (хвост ?url=... меняется),
# поэтому используем CSS-оператор ^= ("начинается с").
# Класс navigation-link нужен, чтобы не попасть в ссылку "login" в подвале.
LOGIN_LINK = (By.CSS_SELECTOR, "a.navigation-link[href^='/login']")
# Альтернатива на XPath - по видимому тексту (normalize-space убирает пробелы по краям)
LOGIN_LINK_XPATH = (By.XPATH, "//a[normalize-space()='Log in']")

# Шаг 2. Заголовок страницы входа: <h1 class="title">Log in</h1>
# Используем как признак "страница входа открылась"
LOGIN_TITLE = (By.CSS_SELECTOR, "h1.title")

# Шаг 3. Поле Email: <input id="email" type="email" formcontrolname="email">
# id есть и уникален - это самый надёжный локатор
EMAIL_INPUT = (By.ID, "email")

# Шаг 4. Поле Password: <input id="password" type="password">
PASSWORD_INPUT = (By.ID, "password")

# Шаг 5. Кнопка "Y'alla!": <button type="submit" disabled>Y’alla!</button>
# Текст содержит "кривой" апостроф ’ - искать по тексту неудобно,
# поэтому ищем по атрибуту type="submit"
YALLA_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

# Шаг 6. Диалог после входа: <div class="dialog-container">
#          <h1 class="title">Logged in</h1> <h2 class="message">Logged in success</h2>
# (Angular Material открывает его внутри <mat-dialog-container>)
SUCCESS_MESSAGE = (By.CSS_SELECTOR, "div.dialog-container h2.message")

# Шаг 7. Кнопка "Ok" в диалоге: <button class="positive-button">Ok</button>
OK_BUTTON = (By.XPATH, "//button[normalize-space()='Ok']")

# Шаг 8. Ссылка "Logout" в шапке (видна только залогиненному пользователю)
LOGOUT_LINK = (By.XPATH, "//a[normalize-space()='Logout']")

driver = webdriver.Chrome()
# Angular-приложение рисует страницу JavaScript-ом уже после загрузки HTML,
# поэтому без явных ожиданий элементы часто "не находятся"
wait = WebDriverWait(driver, 15)

try:
    driver.maximize_window()

    # Открываем первый рабочий адрес: признак рабочей страницы - ссылка "Log in"
    for url in SITE_URLS:
        driver.get(url)
        try:
            wait.until(EC.element_to_be_clickable(LOGIN_LINK))
            print("Сайт открыт:", url)
            break
        except TimeoutException:
            print("Не открылся:", url, "| title:", driver.title)
    else:
        # for ... else: блок else выполняется, если цикл НЕ был прерван break
        raise RuntimeError("Ни один адрес IlCarro не отвечает")

    # --- Шаг 1: ссылка "Log in" ---
    login_link = driver.find_element(*LOGIN_LINK)
    # Оба локатора (CSS и XPath) должны указывать на один и тот же элемент
    assert login_link == driver.find_element(*LOGIN_LINK_XPATH)
    print("1. Log in link:", repr(login_link.text), login_link.get_attribute("href"))
    login_link.click()

    # --- Шаг 2: страница входа открылась ---
    title = wait.until(EC.visibility_of_element_located(LOGIN_TITLE))
    assert "/login" in driver.current_url
    assert title.text == "Log in"
    print("2. Page title:", repr(title.text), "| URL:", driver.current_url)

    # --- Шаг 3: поле Email ---
    email = wait.until(EC.visibility_of_element_located(EMAIL_INPUT))
    assert email.get_attribute("type") == "email"
    print("3. Email input: type =", email.get_attribute("type"),
          "| autocomplete =", email.get_attribute("autocomplete"))

    # --- Шаг 4: поле Password ---
    password = driver.find_element(*PASSWORD_INPUT)
    # type="password" - браузер прячет символы точками
    assert password.get_attribute("type") == "password"
    print("4. Password input: type =", password.get_attribute("type"))

    # --- Шаг 5: кнопка Y'alla! ---
    yalla = driver.find_element(*YALLA_BUTTON)
    # Поля пустые - форма невалидна, кнопка выключена.
    # is_enabled() вернёт False для элемента с атрибутом disabled
    assert not yalla.is_enabled()
    print("5. Submit button:", repr(yalla.text), "| enabled =", yalla.is_enabled())

    # Шаги 6-8 доступны только после входа - здесь просто выводим локаторы
    print("6-8 (после входа, проверить вручную):")
    for name, loc in [("Success message", SUCCESS_MESSAGE),
                      ("Ok button", OK_BUTTON),
                      ("Logout link", LOGOUT_LINK)]:
        print(f"   {name}: {loc[0]} = {loc[1]}")

    print("Все локаторы шагов 1-5 найдены")
finally:
    driver.quit()
