# QA_89M_DemoWebShopSelenium

Selenium project for <https://demowebshop.tricentis.com/>.

## Homework

Other course projects: [QA_89M_IlCarro](https://github.com/oleksiifedoriako/QA_89M_IlCarro).

- HW 24.11.2026: find 10 tags with `By.TAG_NAME` and `By.CSS_SELECTOR`:
  `div`, `a`, `ul`, `li`, `span`, `input`, `img`, `strong`, `h2`, `form` (+ extra `label`, `h3`, `p`).
  Code: [`locators/tag_name_css_selectors.py`](locators/tag_name_css_selectors.py)
- HW 25.11.2026: find 10 elements each with `By.ID`, `By.CLASS_NAME`, attribute (CSS `[attr]`),
  `By.NAME` and `By.XPATH`.
  Code: [`locators/id_class_name_attribute_xpath.py`](locators/id_class_name_attribute_xpath.py)
- HW 07.12.2026: Page Object Model - `LoginPage` and `RegistrationPage` with positive tests.
  Registration asserts "Your registration completed", the Log out link and the user's email
  in the header; login asserts the Log out link is displayed. Test users are generated on each run.
  Code: [`pages/`](pages/), [`tests/`](tests/), [`conftest.py`](conftest.py),
  [`utils/test_data.py`](utils/test_data.py)
- HW 10.12.2026: POM - add to cart / remove from cart. `ProductPage` (add to cart with explicit
  waits for the AJAX notification and the header counter), `CartPage` (product list, remove via
  "Remove" checkbox + "Update shopping cart"), cart locators in `BasePage` header. Positive tests
  assert the cart contains exactly the added product and that the removed product is gone.
  The remove test is independent: fixture `cart_with_products` puts the products in the cart first.
  Code: [`pages/product_page.py`](pages/product_page.py), [`pages/cart_page.py`](pages/cart_page.py),
  [`tests/test_cart.py`](tests/test_cart.py), [`conftest.py`](conftest.py)

## Run

```bash
pip install -r requirements.txt
python locators/tag_name_css_selectors.py
python locators/id_class_name_attribute_xpath.py
```

POM tests (pytest). Each run registers a new generated user (`qa89m_<timestamp>@example.com`):

```bash
python -m pytest -v
```

Cart tests only (guest cart, no login needed):

```bash
python -m pytest tests/test_cart.py -v
```

Headless (PowerShell): `$env:HEADLESS = "1"; python -m pytest -v`.
Optional: set `DEMOWEBSHOP_EMAIL` and `DEMOWEBSHOP_PASSWORD` to run the login test with your own
test account instead of a freshly registered one.
