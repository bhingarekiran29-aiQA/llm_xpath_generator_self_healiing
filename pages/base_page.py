from utils.config import BASE_URL
from llm.xpath_generator import generate_visible_xpaths
from llm.self_healer import find_element_with_self_healing

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def open_url(self):
        self.driver.get(BASE_URL)

    def capture_visible_xpaths(self):
        return generate_visible_xpaths(self.driver)

    def get_title(self):
        return self.driver.title

    def find(self, xpath):
        return find_element_with_self_healing(self.driver, xpath)
