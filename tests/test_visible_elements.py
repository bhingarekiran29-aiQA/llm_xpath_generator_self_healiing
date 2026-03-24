import pytest
from pages.base_page import BasePage

@pytest.mark.smoke
def test_visible_elements_xpath(driver):
    page = BasePage(driver)
    page.open_url()

    xpaths = page.capture_visible_xpaths()

    assert len(xpaths) > 10


