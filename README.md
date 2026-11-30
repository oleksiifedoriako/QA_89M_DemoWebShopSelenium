# QA_89M_DemoWebShopSelenium

Selenium project for <https://demowebshop.tricentis.com/>.

## Homework

- HW 24.11.2026: find 10 tags with `By.TAG_NAME` and `By.CSS_SELECTOR`:
  `div`, `a`, `ul`, `li`, `span`, `input`, `img`, `strong`, `h2`, `form` (+ extra `label`, `h3`, `p`).
  Code: [`locators/tag_name_css_selectors.py`](locators/tag_name_css_selectors.py)
- HW 25.11.2026: find 10 elements each with `By.ID`, `By.CLASS_NAME`, attribute (CSS `[attr]`),
  `By.NAME` and `By.XPATH`.
  Code: [`locators/id_class_name_attribute_xpath.py`](locators/id_class_name_attribute_xpath.py)
- HW 30.11.2026: IlCarro — locators for the login scenario (Log in link, Email, Password,
  Y'alla! button, success dialog, Ok, Logout).
  Code: [`ilcarro/login_locators.py`](ilcarro/login_locators.py)

## Run

```bash
pip install -r requirements.txt
python locators/tag_name_css_selectors.py
python locators/id_class_name_attribute_xpath.py
python ilcarro/login_locators.py
```
