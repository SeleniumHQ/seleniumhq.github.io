# 

URL: https://www.selenium.dev/pt-br/documentation/webdriver/support_features/expected_conditions/

---

[expected_conditions.ja.md](expected_conditions.ja.md)---
title: "Waiting with Expected Conditions"
linkTitle: "Expected Conditions"
weight: 1
description: >
  These are classes used to describe what needs to be waited for.
---

Expected Conditions are used with [Explicit Waits](https://www.selenium.dev/pt-br/documentation/webdriver/waits/index.md#explicit-waits).
Instead of defining the block of code to be executed with a _lambda_, an expected
conditions method can be created to represent common things that get waited on. Some
methods take locators as arguments, others take elements as arguments.

These methods can include conditions such as:

* element exists
* element is stale
* element is visible
* text is visible
* title contains specified value

**Java**

[Expected Conditions Documentation](https://www.selenium.dev/selenium/docs/api/java/org/openqa/selenium/support/ui/ExpectedConditions.html)

```java
WebDriverWait wait = new WebDriverWait(driver, Duration.ofSeconds(2));
wait.until(ExpectedConditions.visibilityOfElementLocated(By.id("revealed")));
```

**Python**

```python
wait = WebDriverWait(driver, timeout=2)
wait.until(EC.visibility_of_element_located((By.ID, "revealed")))
```

**CSharp**

.NET stopped supporting Expected Conditions in Selenium 4 to minimize maintenance hassle and redundancy.

**Ruby**

Ruby makes frequent use of blocks, procs and lambdas and does not need Expected Conditions classes

**JavaScript**

```javascript
await driver.wait(until.elementIsVisible(revealed), 2000);
```

**Kotlin**

_No example for this language yet ([add one](https://www.selenium.dev/pt-br/documentation/about/contributing/code_examples/index.md#creating-examples))._
