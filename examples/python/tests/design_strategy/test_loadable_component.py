from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class EditIssueBasic:
    def __init__(self, driver):
        self.driver = driver

    def set_title(self, title):
        field = self.driver.find_element(By.ID, "issue_title")
        self._clear_and_type(field, title)

    def set_body(self, body):
        field = self.driver.find_element(By.ID, "issue_body")
        self._clear_and_type(field, body)

    def set_how_to_reproduce(self, how_to_reproduce):
        field = self.driver.find_element(By.ID, "issue_form_repro-command")
        self._clear_and_type(field, how_to_reproduce)

    def set_log_output(self, log_output):
        field = self.driver.find_element(By.ID, "issue_form_logs")
        self._clear_and_type(field, log_output)

    def set_operating_system(self, operating_system):
        field = self.driver.find_element(By.ID, "issue_form_operating-system")
        self._clear_and_type(field, operating_system)

    def set_selenium_version(self, selenium_version):
        field = self.driver.find_element(By.ID, "issue_form_selenium-version")
        self._clear_and_type(field, selenium_version)

    def set_browser_version(self, browser_version):
        field = self.driver.find_element(By.ID, "issue_form_browser-versions")
        self._clear_and_type(field, browser_version)

    def set_driver_version(self, driver_version):
        field = self.driver.find_element(By.ID, "issue_form_browser-driver-versions")
        self._clear_and_type(field, driver_version)

    def set_using_grid(self, using_grid):
        field = self.driver.find_element(By.ID, "issue_form_selenium-grid-version")
        self._clear_and_type(field, using_grid)

    def submit(self):
        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        return IssueList(self.driver)

    def _clear_and_type(self, field, text):
        field.clear()
        field.send_keys(text)


class LoadableComponent:
    def load(self):
        raise NotImplementedError("Subclasses must implement this method")

    def is_loaded(self):
        raise NotImplementedError("Subclasses must implement this method")

    def get(self):
        if not self.is_loaded():
            self.load()
        if not self.is_loaded():
            raise Exception("Page not loaded properly.")
        return self


class EditIssue(LoadableComponent):
    def __init__(self, driver, parent=None):
        self.driver = driver
        self.parent = parent

    def load(self):
        if self.parent is not None:
            self.parent.get()

        self.driver.get("https://www.selenium.dev/test-pages/loadable-component/issues/new.html")

    def is_loaded(self):
        return "/issues/new" in self.driver.current_url

    def set_title(self, title):
        field = self.driver.find_element(By.ID, "issue_title")
        self._clear_and_type(field, title)

    def set_body(self, body):
        field = self.driver.find_element(By.ID, "issue_body")
        self._clear_and_type(field, body)

    def set_how_to_reproduce(self, how_to_reproduce):
        field = self.driver.find_element(By.ID, "issue_form_repro-command")
        self._clear_and_type(field, how_to_reproduce)

    def set_log_output(self, log_output):
        field = self.driver.find_element(By.ID, "issue_form_logs")
        self._clear_and_type(field, log_output)

    def set_operating_system(self, operating_system):
        field = self.driver.find_element(By.ID, "issue_form_operating-system")
        self._clear_and_type(field, operating_system)

    def set_selenium_version(self, selenium_version):
        field = self.driver.find_element(By.ID, "issue_form_selenium-version")
        self._clear_and_type(field, selenium_version)

    def set_browser_version(self, browser_version):
        field = self.driver.find_element(By.ID, "issue_form_browser-versions")
        self._clear_and_type(field, browser_version)

    def set_driver_version(self, driver_version):
        field = self.driver.find_element(By.ID, "issue_form_browser-driver-versions")
        self._clear_and_type(field, driver_version)

    def set_using_grid(self, using_grid):
        field = self.driver.find_element(By.ID, "issue_form_selenium-grid-version")
        self._clear_and_type(field, using_grid)

    def submit(self):
        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        return IssueList(self.driver)

    def _clear_and_type(self, field, text):
        field.clear()
        field.send_keys(text)


class IssueList(LoadableComponent):
    def __init__(self, driver):
        self.driver = driver

    def load(self):
        self.driver.get("https://www.selenium.dev/test-pages/loadable-component/issues.html")

    def is_loaded(self):
        url = self.driver.current_url
        return "/issues" in url and "/issues/" not in url


class ProjectPage(LoadableComponent):
    def __init__(self, driver, project_name):
        self.driver = driver
        self.project_name = project_name

    def load(self):
        self.driver.get("https://www.selenium.dev/test-pages/loadable-component/project.html")

    def is_loaded(self):
        return self.project_name in self.driver.title


class SecuredPage(LoadableComponent):
    def __init__(self, driver, parent, username, password):
        self.driver = driver
        self.parent = parent
        self.username = username
        self.password = password

    def load(self):
        self.parent.get()

        original_url = self.driver.current_url

        # Sign in
        self.driver.get("https://www.selenium.dev/test-pages/loadable-component/login.html")
        self.driver.find_element(By.NAME, "Email").send_keys(self.username)
        password_field = self.driver.find_element(By.NAME, "Passwd")
        password_field.send_keys(self.password)
        password_field.submit()

        # Now return to the original URL
        self.driver.get(original_url)

    def is_loaded(self):
        # If you're signed in, you have the option of picking a different login.
        # Let's check for the presence of that.
        return len(self.driver.find_elements(By.ID, "multilogin-dropdown")) > 0


class ActionBot:
    def __init__(self, driver):
        self.driver = driver

    def click(self, locator):
        self.driver.find_element(*locator).click()

    def submit(self, locator):
        self.driver.find_element(*locator).submit()

    def type(self, locator, text):
        """Type something into an input field. WebDriver doesn't normally clear these
        before typing, so this method does that first. It also sends a return key
        to move the focus out of the element."""
        element = self.driver.find_element(*locator)
        element.clear()
        element.send_keys(text + "\n")


def test_nested_loadable_components(driver):
    project = ProjectPage(driver, "Selenium")
    secured_page = SecuredPage(driver, project, "example", "not-a-real-password")

    edit_issue = EditIssue(driver, secured_page).get()
    edit_issue.set_title("Title")
    edit_issue.set_body("Body")
    edit_issue.set_how_to_reproduce("How to Reproduce")
    edit_issue.set_log_output("Log Output")
    edit_issue.set_operating_system("Operating System")
    edit_issue.set_selenium_version("Selenium Version")
    edit_issue.set_browser_version("Browser Version")
    edit_issue.set_driver_version("Driver Version")
    edit_issue.set_using_grid("I Am Using Grid")
    issue_list = edit_issue.submit()

    WebDriverWait(driver, 5).until(EC.url_contains("issues.html"))
    issue_list.get()
    assert driver.find_element(By.CLASS_NAME, "issue").text == "Title"
