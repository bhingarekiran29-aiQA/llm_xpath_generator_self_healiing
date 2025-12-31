from pages.base_page import BasePage

def test_self_healing_demo(driver):
    page = BasePage(driver)
    page.open_url()

    # ❌ intentionally wrong XPath
    broken_xpath = "//button[@id='submit-btn-old']"

    element = page.find(broken_xpath)

    assert element.is_displayed()
