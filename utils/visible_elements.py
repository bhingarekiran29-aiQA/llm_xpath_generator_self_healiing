from selenium.webdriver.common.by import By

VISIBLE_TAGS = [
    "a", "button", "input", "select", "textarea",
    "label", "div", "span"
]

def get_visible_elements(driver):
    visible_elements = []

    for tag in VISIBLE_TAGS:
        elements = driver.find_elements(By.TAG_NAME, tag)

        for el in elements:
            try:
                if el.is_displayed():
                    visible_elements.append(el)
            except Exception:
                continue

    return visible_elements
