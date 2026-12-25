from selenium.webdriver.common.by import By
from selenium.webdriver.support.events import AbstractEventListener, EventFiringWebDriver


class ClickListener(AbstractEventListener):
    def __init__(self):
        self.events = []

    def before_click(self, element, driver):
        self.events.append("before click")

    def after_click(self, element, driver):
        self.events.append("after click")


def test_click_listener(driver):
    listener = ClickListener()
    event_driver = EventFiringWebDriver(driver, listener)

    event_driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    event_driver.find_element(By.TAG_NAME, "button").click()

    assert listener.events == ["before click", "after click"]