---
title: "与IFrames和frames一起工作"
linkTitle: "Frames"
weight: 6
aliases: [
"/documentation/webdriver/browser/frames/"
]
---

框架是一种现在已被弃用的方法，用于从同一域中的多个文档构建站点布局。除非你使用的是 HTML5
之前的 webapp，否则你不太可能与他们合作。内嵌框架允许插入来自完全不同领域的文档，并且仍然经常使用。


如果您需要使用框架或 iframe, WebDriver 允许您以相同的方式使用它们。考虑 iframe 中的一个按钮。
如果我们使用浏览器开发工具检查元素，我们可能会看到以下内容:

```html
<div id="modal">
  <iframe id="buttonframe" name="myframe" src="https://seleniumhq.github.io">
   <button>Click here</button>
 </iframe>
</div>
```

如果不是 iframe，我们可能会使用如下方式点击按钮:

{{< tabpane langEqualsHeader=true >}}
{{< tab header="Java" >}}
// 这不会工作
driver.findElement(By.tagName("button")).click();
{{< /tab >}}
{{< tab header="Python" >}}
    # 这不会工作
driver.find_element(By.TAG_NAME, 'button').click()
{{< /tab >}}
{{< tab header="CSharp" >}}
// 这不会工作
driver.FindElement(By.TagName("button")).Click();
{{< /tab >}}
{{< tab header="Ruby" >}}
    # 这不会工作
driver.find_element(:tag_name,'button').click
{{< /tab >}}
{{< tab header="JavaScript" >}}
// 这不会工作
await driver.findElement(By.css('button')).click();
{{< /tab >}}
{{< tab header="Kotlin" >}}
// 这不会工作
driver.findElement(By.tagName("button")).click()
{{< /tab >}}
{{< /tabpane >}}

但是，如果 iframe 之外没有按钮，那么您可能会得到一个 _no such element 无此元素_ 的错误。
这是因为 Selenium 只知道顶层文档中的元素。为了与按钮进行交互，我们需要首先切换到框架，
这与切换窗口的方式类似。WebDriver 提供了三种切换到帧的方法。

## 使用 WebElement

使用 WebElement 进行切换是最灵活的选择。您可以使用首选的选择器找到框架并切换到它。

{{< tabpane langEqualsHeader=true >}}

 {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/interactions/FramesTest.java#L38-L46" >}}
  {{< /tab >}}

     {{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/interactions/test_frames.py#L24-L32" >}}
{{< /tab >}}

      {{< tab header="CSharp" text=true >}}
{{< gh-codeblock path="/examples/dotnet/SeleniumDocs/Interactions/FramesTest.cs#L38-L46" >}}
{{< /tab >}}

{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/interactions/frames_spec.rb#L26-L33" >}}
{{< /tab >}}


{{< tab header="JavaScript" text=true >}}
{{< gh-codeblock path="/examples/javascript/test/interactions/frames.spec.js#L17-L25" >}}
{{< /tab >}}
{{< tab header="Kotlin" text=true >}}
{{< gh-codeblock path="/examples/kotlin/src/test/kotlin/dev/selenium/interactions/FramesTest.kt#L15-L23" >}}
{{< /tab >}}
{{< /tabpane >}}

## 使用 name 或 id

如果您的 frame 或 iframe 具有 id 或 name 属性，则可以使用该属性。如果名称或 id 在页面上不是唯一的，
那么将切换到找到的第一个。

{{< tabpane langEqualsHeader=true >}}
 {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/interactions/FramesTest.java#L50-L58" >}}
  {{< /tab >}}
  
{{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/interactions/test_frames.py#L34-L42" >}}
{{< /tab >}}
  
  {{< tab header="CSharp" text=true >}}
{{< gh-codeblock path="/examples/dotnet/SeleniumDocs/Interactions/FramesTest.cs#L50-L58" >}}
{{< /tab >}}


{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/interactions/frames_spec.rb#L36-L43" >}}
{{< /tab >}}


{{< tab header="JavaScript" text=true >}}
{{< gh-codeblock path="/examples/javascript/test/interactions/frames.spec.js#L34-L39" >}}
{{< gh-codeblock path="/examples/javascript/test/interactions/frames.spec.js#L48-L53" >}}
{{< /tab >}}
{{< tab header="Kotlin" text=true >}}
{{< gh-codeblock path="/examples/kotlin/src/test/kotlin/dev/selenium/interactions/FramesTest.kt#L33-L42" >}}
{{< /tab >}}
{{< /tabpane >}}

## 使用索引

还可以使用frame的索引，
例如可以使用JavaScript中的
_window.frames_ 进行查询.

{{< tabpane langEqualsHeader=true >}}
         {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/interactions/FramesTest.java#L62-L63" >}}
  {{< /tab >}}
 
  {{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/interactions/test_frames.py#L45-L46" >}}
{{< /tab >}}



      {{< tab header="CSharp" text=true >}}
{{< gh-codeblock path="/examples/dotnet/SeleniumDocs/Interactions/FramesTest.cs#L62-L63" >}}
{{< /tab >}}

{{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/interactions/frames_spec.rb#L46-L47" >}}
{{< /tab >}}

{{< tab header="JavaScript" text=true >}}
{{< gh-codeblock path="/examples/javascript/test/interactions/frames.spec.js#L62-L63" >}}
{{< /tab >}}
{{< tab header="Kotlin" text=true >}}
{{< gh-codeblock path="/examples/kotlin/src/test/kotlin/dev/selenium/interactions/FramesTest.kt#L52-L53" >}}
{{< /tab >}}
{{< /tabpane >}}


## 离开框架

离开 iframe 或 frameset，切换回默认内容，如下所示:

{{< tabpane langEqualsHeader=true >}}
    {{< tab header="Java" text=true >}}
{{< gh-codeblock path="/examples/java/src/test/java/dev/selenium/interactions/FramesTest.java#L66-L67" >}}
  {{< /tab >}}
    {{< tab header="Python" text=true >}}
{{< gh-codeblock path="/examples/python/tests/interactions/test_frames.py#L49-L50" >}}
{{< /tab >}}
        {{< tab header="CSharp" text=true >}}
{{< gh-codeblock path="/examples/dotnet/SeleniumDocs/Interactions/FramesTest.cs#L66-L67" >}}
{{< /tab >}}

 {{< tab header="Ruby" text=true >}}
{{< gh-codeblock path="/examples/ruby/spec/interactions/frames_spec.rb#L49-L50" >}}
{{< /tab >}}


{{< tab header="JavaScript" text=true >}}
{{< gh-codeblock path="/examples/javascript/test/interactions/frames.spec.js#L72-L73" >}}
{{< /tab >}}
{{< tab header="Kotlin" text=true >}}
{{< gh-codeblock path="/examples/kotlin/src/test/kotlin/dev/selenium/interactions/FramesTest.kt#L63-L64" >}}
{{< /tab >}}
{{< /tabpane >}}
