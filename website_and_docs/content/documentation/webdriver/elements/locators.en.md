---
title: "Locator strategies"
linkTitle: "Locators"
weight: 1
aliases: [
"/documentation/webdriver/relative_locators/"
]
description: >
  Ways to identify one or more specific elements in the DOM.
---

A locator is a way to identify elements on a page. It is the argument passed to the
[Finding element]({{< ref "finders.md" >}}) methods.

Check out our [encouraged test practices]({{< ref "/documentation/test_practices/encouraged" >}}) for tips on
[locators]({{< ref "/documentation/test_practices/encouraged/locators.md" >}}), including which to use when and
why to declare locators separately from the finding methods.

## Traditional Locators

Selenium provides support for these 8 traditional locator strategies in WebDriver:

| Locator           | Description |
|-------------------| ---------- |
| class name        | Locates elements whose class name contains the search value (compound class names are not permitted) |
| css selector      | Locates elements matching a CSS selector |
| id                | Locates elements whose ID attribute matches the search value |
| name              | Locates elements whose NAME attribute matches the search value |
| link text         | Locates anchor elements whose visible text matches the search value |
| partial link text | Locates anchor elements whose visible text contains the search value. If multiple elements are matching, only the first one will be selected. |
| tag name          | Locates elements whose tag name matches the search value |
| xpath             | Locates elements matching an XPath expression |

## Creating Locators

To work on a web element using Selenium, we need to first locate it on the web page.
Selenium provides us above mentioned ways, using which we can locate element on the 
page. To understand and create locator we will use the following HTML snippet.

```html
<html>
<body>
<style>
.information {
  background-color: white;
  color: black;
  padding: 10px;
}
</style>
<h2>Contact Selenium</h2>

<form>
  <input type="radio" name="gender" value="m" />Male &nbsp;
  <input type="radio" name="gender" value="f" />Female <br>
  <br>
  <label for="fname">First name:</label><br>
  <input class="information" type="text" id="fname" name="fname" value="Jane"><br><br>
  <label for="lname">Last name:</label><br>
  <input class="information" type="text" id="lname" name="lname" value="Doe"><br><br>
  <label for="newsletter">Newsletter:</label>
  <input type="checkbox" name="newsletter" value="1" /><br><br>
  <input type="submit" value="Submit">
</form> 

<p>To know more about Selenium, visit the official page 
<a href ="www.selenium.dev">Selenium Official Page</a> 
</p>

</body>
</html>
```

## class name
HTML elements often feature a class attribute, just like the one in the snippet above. 
In Selenium, we can locate these specific elements using the class name locator.
{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
  {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/elements/LocatorTest.java#L34" >}}
  {{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L8-L10" >}}
{{< /tab >}}
{{< tab header="CSharp" text=true >}}
{{< gh-codeblock path="/examples/dotnet/SeleniumDocs/Elements/LocatorsTest.cs#L20-L21" >}}
{{< /tab >}}
  {{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L7" >}}
  {{< /tab >}}
  {{< tab header="JavaScript" text=true >}}
{{< gh-codeblock path="/examples/javascript/test/elements/locators.spec.js#L6-L8" >}}
  {{< /tab >}}
  {{< tab header="Kotlin" >}}
    val driver = ChromeDriver()
	val loc: WebElement = driver.findElement(By.className("information"))
  {{< /tab >}}
{{< /tabpane >}} 

## css selector
CSS is the language used to style HTML pages. We can use css selector locator strategy
to identify the element on the page. If the element has an id, we create the locator
as css = #id. Otherwise the format we follow is css =[attribute=value] .
Let us see an example from above HTML snippet. We will create locator for First Name 
textbox, using css. 

{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
 {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/elements/LocatorTest.java#L41" >}}
  {{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L18-L20" >}}
{{< /tab >}}
{{< tab header="CSharp" text=true >}}
{{< gh-codeblock path="/examples/dotnet/SeleniumDocs/Elements/LocatorsTest.cs#L23-L24" >}}
{{< /tab >}}
{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L11" >}}
{{< /tab >}}
  {{< tab header="JavaScript" text=true >}}
{{< gh-codeblock path="/examples/javascript/test/elements/locators.spec.js#L20-L22" >}}
  {{< /tab >}}
  {{< tab header="Kotlin" >}}
    val driver = ChromeDriver()
	val loc: WebElement = driver.findElement(By.css("#fname"))
  {{< /tab >}}
{{< /tabpane >}} 

## id
We can use the ID attribute of an element in a web page to locate it. 
Ideally the ID property should be unique for each element on the web page. 
We will identify the Last Name field using it. 

{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
 {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/elements/LocatorTest.java#L48" >}}
  {{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L28-L30" >}}
{{< /tab >}}
{{< tab header="CSharp" text=true >}}
{{< gh-codeblock path="/examples/dotnet/SeleniumDocs/Elements/LocatorsTest.cs#L26-L27" >}}
{{< /tab >}}
{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L15" >}}
{{< /tab >}}
  {{< tab header="JavaScript" text=true >}}
{{< gh-codeblock path="/examples/javascript/test/elements/locators.spec.js#L35-L37" >}}
  {{< /tab >}}
  {{< tab header="Kotlin" >}}
    val driver = ChromeDriver()
	val loc: WebElement = driver.findElement(By.id("lname"))
  {{< /tab >}}
{{< /tabpane >}} 


## name
We can use the NAME attribute of an element in a web page to locate it. 
Ideally the NAME property should be unique for each element on the web page. 
We will identify the Newsletter checkbox using it. 

{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
  {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/elements/LocatorTest.java#L55" >}}
  {{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L38-L40" >}}
{{< /tab >}}
{{< tab header="CSharp" text=true >}}
{{< gh-codeblock path="/examples/dotnet/SeleniumDocs/Elements/LocatorsTest.cs#L29-L30" >}}
{{< /tab >}}
{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L19" >}}
{{< /tab >}}
  {{< tab header="JavaScript" text=true >}}
{{< gh-codeblock path="/examples/javascript/test/elements/locators.spec.js#L50-L52" >}}
  {{< /tab >}}
  {{< tab header="Kotlin" >}}
    val driver = ChromeDriver()
	val loc: WebElement = driver.findElement(By.name("newsletter"))
  {{< /tab >}}
{{< /tabpane >}} 

## link text 
If the element we want to locate is a link, we can use the link text locator
to identify it on the web page. The link text is the visible text of the link. 
In the HTML snippet shared, we have a link available, let's see how will we locate it. 
{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
  {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/elements/LocatorTest.java#L62" >}}
  {{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L48-L50" >}}
{{< /tab >}}
{{< tab header="CSharp" text=true >}}
{{< gh-codeblock path="/examples/dotnet/SeleniumDocs/Elements/LocatorsTest.cs#L32-L33" >}}
{{< /tab >}}
{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L23" >}}
{{< /tab >}}
  {{< tab header="JavaScript" text=true >}}
{{< gh-codeblock path="/examples/javascript/test/elements/locators.spec.js#L67-L69" >}}
  {{< /tab >}}
  {{< tab header="Kotlin" >}}
    val driver = ChromeDriver()
	val loc: WebElement = driver.findElement(By.linkText("Selenium Official Page"))
  {{< /tab >}}
{{< /tabpane >}} 

## partial link text 
For links, we can use the partial link text locator to identify elements 
based on a portion of their visible text, rather than needing the entire string.
{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
  {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/elements/LocatorTest.java#L69" >}}
  {{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L58-L60" >}}
{{< /tab >}}
{{< tab header="CSharp" text=true >}}
{{< gh-codeblock path="/examples/dotnet/SeleniumDocs/Elements/LocatorsTest.cs#L35-L36" >}}
{{< /tab >}}
{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L27" >}}
{{< /tab >}}
  {{< tab header="JavaScript" text=true >}}
{{< gh-codeblock path="/examples/javascript/test/elements/locators.spec.js#L80-L82" >}}
  {{< /tab >}}
  {{< tab header="Kotlin" >}}
    val driver = ChromeDriver()
	val loc: WebElement = driver.findElement(By.partialLinkText("Official Page"))
  {{< /tab >}}
{{< /tabpane >}} 

## tag name
We can use the HTML TAG itself of the web element to identify it on the page.
From the above HTML snippet shared, lets identify the link, using its html tag "a". 
{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
   {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/elements/LocatorTest.java#L76" >}}
  {{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L68-L70" >}}
{{< /tab >}}
{{< tab header="CSharp" text=true >}}
{{< gh-codeblock path="/examples/dotnet/SeleniumDocs/Elements/LocatorsTest.cs#L38-L39" >}}
{{< /tab >}}
{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L31" >}}
{{< /tab >}}
  {{< tab header="JavaScript" text=true >}}
{{< gh-codeblock path="/examples/javascript/test/elements/locators.spec.js#L93-L95" >}}
  {{< /tab >}}
  {{< tab header="Kotlin" >}}
    val driver = ChromeDriver()
	val loc: WebElement = driver.findElement(By.tagName("a"))
  {{< /tab >}}
{{< /tabpane >}} 

## xpath 
Think of an HTML document as an XML tree—you can navigate through this structure using XPath.
An absolute XPath starts from the very root of the document (e.g., /html/form/input[1] 
selects the male radio button).
A relative XPath targets elements directly (e.g., //input[@name='fname'] selects 
the first name text box).
Let's see an example to create the XPath locator for the female radio button.
{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
   {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/elements/LocatorTest.java#L83" >}}
  {{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L78-L80" >}}
{{< /tab >}}
{{< tab header="CSharp" text=true >}}
{{< gh-codeblock path="/examples/dotnet/SeleniumDocs/Elements/LocatorsTest.cs#L41-L42" >}}
{{< /tab >}}
{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L35" >}}
{{< /tab >}}
  {{< tab header="JavaScript" text=true >}}
{{< gh-codeblock path="/examples/javascript/test/elements/locators.spec.js#L106-L108" >}}
  {{< /tab >}}
  {{< tab header="Kotlin" >}}
    import org.openqa.selenium.By
    val driver = ChromeDriver()
	  val loc: WebElement = driver.findElement(By.xpath('//input[@value='f']'))
  {{< /tab >}}
{{< /tabpane >}} 

## Utilizing Locators

The FindElement makes using locators a breeze! For most languages, 
all you need to do is utilize `webdriver.common.by.By`, however in 
others it's as simple as setting a parameter in the FindElement function

### By

{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
  {{< tab header="Java" >}}
    import org.openqa.selenium.By;
    WebDriver driver = new ChromeDriver();
	driver.findElement(By.className("information"));
  {{< /tab >}}
  {{< tab header="Python" >}}
    from selenium.webdriver.common.by import By
    driver = webdriver.Chrome()
	driver.find_element(By.CLASS_NAME, "information")
  {{< /tab >}}
  {{< tab header="CSharp" >}}
    var driver = new ChromeDriver();
	driver.FindElement(By.ClassName("information"));
  {{< /tab >}}
  {{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L7" >}}
  {{< /tab >}}
  {{< tab header="JavaScript" >}}
    let driver = await new Builder().forBrowser('chrome').build();
	const loc = await driver.findElement(By.className('information'));
  {{< /tab >}}
  {{< tab header="Kotlin" >}}
    import org.openqa.selenium.By
    val driver = ChromeDriver()
	val loc: WebElement = driver.findElement(By.className("information"))
  {{< /tab >}}
{{< /tabpane >}} 

### ByChained

The `ByChained` class enables you to _chain_ two By locators together. For example, instead of having to locate a parent element, 
and then a child element of that parent, you can instead combine those two `FindElement()` functions into one.

{{< tabpane langEqualsHeader=true >}}
  {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/elements/LocatorTest.java#L102-L103">}}
  {{< /tab >}}
  {{< tab header="Python" text=true >}}
  {{< badge-code >}}
  {{< /tab >}}
  {{< tab header="CSharp" text=true >}}
  {{< badge-code >}}
  {{< /tab >}}
  {{< tab header="Ruby" text=true >}}
  {{< badge-code >}}
  {{< /tab >}}
  {{< tab header="JavaScript" text=true >}}
  {{< badge-code >}}
  {{< /tab >}}
  {{< tab header="Kotlin" text=true >}}
    {{< badge-code >}}
  {{< /tab >}}
{{< /tabpane >}} 

### ByAll

The `ByAll` class enables you to utilize two By locators at once, finding elements that match _either_ of your By locators. 
For example, instead of having to utilize two `FindElement()` functions to find the username and password input fields 
separately, you can instead find them together in one clean `FindElements()`

{{< tabpane langEqualsHeader=true >}}
  {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/elements/LocatorTest.java#L92-L93">}}
  {{< /tab >}}
  {{< tab header="Python" text=true >}}
  {{< badge-code >}}
  {{< /tab >}}
  {{< tab header="CSharp" text=true >}}
  {{< badge-code >}}
  {{< /tab >}}
  {{< tab header="Ruby" text=true >}}
  {{< badge-code >}}
  {{< /tab >}}
  {{< tab header="JavaScript" text=true >}}
  {{< badge-code >}}
  {{< /tab >}}
  {{< tab header="Kotlin" text=true >}}
    {{< badge-code >}}
  {{< /tab >}}
{{< /tabpane >}} 

## Relative Locators

**Selenium 4** introduces Relative Locators (previously
called _Friendly Locators_). These locators are helpful when it is not easy to construct a locator for
the desired element, but easy to describe spatially where the element is in relation to an element that does have
an easily constructed locator.

### How it works

Selenium uses the JavaScript function
[getBoundingClientRect()](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect)
to determine the size and position of elements on the page, and can use this information to locate neighboring elements.

Relative locator methods can take as the argument for the point of origin, either a previously located element reference, 
or another locator. In these examples we'll be using locators only, but you could swap the locator in the final method with
an element object and it will work the same.

Let us consider the below example for understanding the relative locators.

{{< figure src="/images/documentation/webdriver/relative_locators.png" class="img-responsive text-center" alt="Relative Locators">}}

### Available relative locators

#### Above

If the email text field element is not easily identifiable for some reason, but the password text field element is,
we can locate the text field element using the fact that it is an "input" element "above" the password element. 

{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
{{< tab header="Java" >}}
By emailLocator = RelativeLocator.with(By.tagName("input")).above(By.id("password"));
{{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L93-L94" >}}
{{< /tab >}}
{{< tab header="CSharp" >}}
var emailLocator = RelativeBy.WithLocator(By.TagName("input")).Above(By.Id("password"));
{{< /tab >}}
{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L40" >}}
{{< /tab >}}
{{< tab header="JavaScript" >}}
let emailLocator = locateWith(By.tagName('input')).above(By.id('password'));
{{< /tab >}}
{{< tab header="Kotlin" >}}
val emailLocator = RelativeLocator.with(By.tagName("input")).above(By.id("password"))
{{< /tab >}}
{{< /tabpane >}}

#### Below

If the password text field element is not easily identifiable for some reason, but the email text field element is,
we can locate the text field element using the fact that it is an "input" element "below" the email element.

{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
{{< tab header="Java" >}}
By passwordLocator = RelativeLocator.with(By.tagName("input")).below(By.id("email"));
{{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L101-L102" >}}
{{< /tab >}}
{{< tab header="CSharp" >}}
var passwordLocator = RelativeBy.WithLocator(By.TagName("input")).Below(By.Id("email"));
{{< /tab >}}
{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L44" >}}
{{< /tab >}}
{{< tab header="JavaScript" >}}
let passwordLocator = locateWith(By.tagName('input')).below(By.id('email'));
{{< /tab >}}
{{< tab header="Kotlin" >}}
val passwordLocator = RelativeLocator.with(By.tagName("input")).below(By.id("email"))
{{< /tab >}}
{{< /tabpane >}}

#### Left of

If the cancel button is not easily identifiable for some reason, but the submit button element is,
we can locate the cancel button element using the fact that it is a "button" element to the "left of" the submit element.
    
{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
{{< tab header="Java" >}}
By cancelLocator = RelativeLocator.with(By.tagName("button")).toLeftOf(By.id("submit"));
{{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L109-L110" >}}
{{< /tab >}}
{{< tab header="CSharp" >}}
var cancelLocator = RelativeBy.WithLocator(By.tagName("button")).LeftOf(By.Id("submit"));
{{< /tab >}}
{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L48" >}}
{{< /tab >}}
{{< tab header="JavaScript" >}}
let cancelLocator = locateWith(By.tagName('button')).toLeftOf(By.id('submit'));
{{< /tab >}}
{{< tab header="Kotlin" >}}
val cancelLocator = RelativeLocator.with(By.tagName("button")).toLeftOf(By.id("submit"))
{{< /tab >}}
{{< /tabpane >}}

#### Right of

If the submit button is not easily identifiable for some reason, but the cancel button element is,
we can locate the submit button element using the fact that it is a "button" element "to the right of" the cancel element.

{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
{{< tab header="Java" >}}
By submitLocator = RelativeLocator.with(By.tagName("button")).toRightOf(By.id("cancel"));
{{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L117-L118" >}}
{{< /tab >}}
{{< tab header="CSharp" >}}
var submitLocator = RelativeBy.WithLocator(By.tagName("button")).RightOf(By.Id("cancel"));
{{< /tab >}}
{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L52" >}}
{{< /tab >}}
{{< tab header="JavaScript" >}}
let submitLocator = locateWith(By.tagName('button')).toRightOf(By.id('cancel'));
{{< /tab >}}
{{< tab header="Kotlin" >}}
val submitLocator = RelativeLocator.with(By.tagName("button")).toRightOf(By.id("cancel"))
{{< /tab >}}
{{< /tabpane >}}

#### Near

If the relative positioning is not obvious, or it varies based on window size, you can use the near method to 
identify an element that is at most `50px` away from the provided locator.
One great use case for this is to work with a form element that doesn't have an easily constructed locator,
but its associated [input label element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/label) does.

{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
{{< tab header="Java" >}}
By emailLocator = RelativeLocator.with(By.tagName("input")).near(By.id("lbl-email"));
{{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L125-L126" >}}
{{< /tab >}}
{{< tab header="CSharp" >}}
var emailLocator = RelativeBy.WithLocator(By.tagName("input")).Near(By.Id("lbl-email"));
{{< /tab >}}
{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L56" >}}
{{< /tab >}}
{{< tab header="JavaScript" >}}
let emailLocator = locateWith(By.tagName('input')).near(By.id('lbl-email'));
{{< /tab >}}
{{< tab header="Kotlin" >}}
val emailLocator = RelativeLocator.with(By.tagName("input")).near(By.id("lbl-email"));
{{< /tab >}}
{{< /tabpane >}}

### Chaining relative locators

You can also chain locators if needed. Sometimes the element is most easily identified as being both above/below one element and right/left of another.

{{< tabpane langEqualsHeader=true >}}
{{< badge-examples >}}
{{< tab header="Java" >}}
By submitLocator = RelativeLocator.with(By.tagName("button")).below(By.id("email")).toRightOf(By.id("cancel"));
{{< /tab >}}
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/elements/test_locators.py#L133-L134" >}}
{{< /tab >}}
{{< tab header="CSharp" >}}
var submitLocator = RelativeBy.WithLocator(By.tagName("button")).Below(By.Id("email")).RightOf(By.Id("cancel"));
{{< /tab >}}
{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/elements/locators_spec.rb#L60" >}}
{{< /tab >}}
{{< tab header="JavaScript" >}}
let submitLocator = locateWith(By.tagName('button')).below(By.id('email')).toRightOf(By.id('cancel'));
{{< /tab >}}
{{< tab header="Kotlin" >}}
val submitLocator = RelativeLocator.with(By.tagName("button")).below(By.id("email")).toRightOf(By.id("cancel"))
{{< /tab >}}
{{< /tabpane >}}
