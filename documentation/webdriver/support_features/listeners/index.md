# Command Listeners

URL: https://www.selenium.dev/documentation/webdriver/support_features/listeners/
Site index: https://www.selenium.dev/llms.txt

---

These allow you to execute custom actions in every time specific Selenium commands are sent

**Java**

```java
// The decorator calls the listener through reflection, so the class must be public
public static class RecordingListener implements WebDriverListener {
  final List<String> events = new ArrayList<>();

  @Override
  public void afterGet(WebDriver driver, String url) {
    events.add("navigated to " + url);
  }

  @Override
  public void beforeClick(WebElement element) {
    events.add("clicking " + element.getDomAttribute("id"));
  }
}
```

```java
RecordingListener listener = new RecordingListener();
WebDriver eventDriver = new EventFiringDecorator<>(listener).decorate(driver);

eventDriver.get("https://www.selenium.dev/selenium/web/formPage.html");
eventDriver.findElement(By.id("checky")).click();
```

**Python**

```python
class RecordingListener(AbstractEventListener):
    def __init__(self):
        self.events = []

    def after_navigate_to(self, url, driver):
        self.events.append(f"navigated to {url}")

    def before_click(self, element, driver):
        self.events.append(f"clicking {element.get_attribute('id')}")
```

```python
listener = RecordingListener()
event_driver = EventFiringWebDriver(driver, listener)

event_driver.get("https://www.selenium.dev/selenium/web/formPage.html")
event_driver.find_element(By.ID, "checky").click()
```

**CSharp**

_No example for this language yet ([add one](https://www.selenium.dev/documentation/about/contributing/code_examples/index.md#creating-examples))._

**Ruby**

_No example for this language yet ([add one](https://www.selenium.dev/documentation/about/contributing/code_examples/index.md#creating-examples))._

**JavaScript**

_No example for this language yet ([add one](https://www.selenium.dev/documentation/about/contributing/code_examples/index.md#creating-examples))._

**Kotlin**

_No example for this language yet ([add one](https://www.selenium.dev/documentation/about/contributing/code_examples/index.md#creating-examples))._
