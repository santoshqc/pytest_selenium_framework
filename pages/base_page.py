from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url: str):
        self.driver.get(url)

    def find_element(self, locator: tuple):
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator: tuple):
        elem = self.wait.until(EC.element_to_be_clickable(locator))
        elem.click()

    def type(self, locator: tuple, text: str):
        elem = self.find_element(locator)
        elem.clear()
        elem.send_keys(text)

    def text_of(self, locator: tuple) -> str:
        return self.find_element(locator).text.strip()

    def is_visible(self, locator: tuple) -> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False