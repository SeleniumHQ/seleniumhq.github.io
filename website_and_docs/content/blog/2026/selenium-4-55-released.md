---
title: "Selenium 4.55 Released!"
linkTitle: "Selenium 4.55 Released!"
date: 2026-12-10
tags: [ "selenium" ]
categories: [ "releases" ]
author: Diego Molina [@diemol](https://www.diemol.com)
images:
  - "/images/blog/2026/selenium_4.55.jpg"
description: >
  Today we're happy to announce that Selenium 4.55 has been released!
---

We’re excited to announce the release of **Selenium 4.55** for JavaScript, Ruby, Python, .NET, Java
and the Grid! 🎉

Links to all assets can be found on our [downloads page][downloads].


---

# Selenium 4.55 Released

## ✨ Highlights

- **Typed BiDi errors**: Java throws typed exceptions for BiDi error responses, and JavaScript
  throws `WebDriverError` from its generated BiDi modules.
- **Stricter BiDi map entries**: the BiDi schema now types map entries as `[key, value]` pairs,
  and Java and JavaScript reject entries that do not match.
- **[Java]** BiDi web extension support was added.
- **[Ruby]** BiDi support got a big round of work: the bridge tracks the current window and the
  browsing context tree, network authentication challenges are handled, and HTTP commands are
  thread safe.
- **[Python]** Low-level BiDi modules got local event listeners, and inbound BiDi payloads are
  immutable.
- **[Grid]** Kubernetes Jobs no longer get an `activeDeadlineSeconds` value set.
- **Browser quirks**: Selenium accepts the `-1` response status Chrome sends on
  `network.authRequired`, and the empty `session.subscribe` result Safari sends.

---

## 📦 Notable Changes

### Java
- BiDi web extension support was added.
- BiDi error responses throw typed exceptions, and BiDi map entries that are not a
  `[key, value]` pair are rejected.
- `Quotes.escape` keeps every trailing double quote.
- Closing a WebSocket the peer already closed no longer fails.
- `remote_driver` packages are open to the api module, and `Selenium-Version` is back in the
  `selenium-api` manifest.

### Python
- Low-level BiDi modules have local event listeners, and inbound BiDi payloads are immutable.
- The W3C "unknown method" error maps to `UnknownMethodException`.
- `Service` keeps an explicitly empty `env` mapping, and cleans up its resources after shutdown.

### Ruby
- The BiDi bridge tracks the current window and the browsing context tree, and network
  authentication challenges are handled.
- HTTP commands are thread safe, BiDi handler errors are raised at the next command, and
  WebSocket writes are serialized.
- New Session capabilities are sent as `firstMatch` only, and BiDi is enabled from the new session
  response.
- Session creation fails when BiDi was requested but no `webSocketUrl` came back.
- Reaching the BiDi implementation from the driver and `Network` is deprecated.
- The Selenium user agent is sent on driver status and shutdown requests.

### JavaScript
- Generated BiDi modules throw `WebDriverError`.
- BiDi map entries that are not a `[key, value]` pair are rejected.

### Grid
- Kubernetes Jobs no longer get an `activeDeadlineSeconds` value set.

### Selenium Manager
- The offline fallback finds the cached Grid jar.

### Build & Infra
- Each binding's lint job checks formatting, and API docs are built nightly.
- JavaScript Edge tests run on Grid, and several flaky tests were stabilized.
- `AUTHORS` respects the contributor privacy opt-out.

### 🐳 Docker Selenium

Released as
[4.55.0-20261212](https://github.com/SeleniumHQ/docker-selenium/releases/tag/4.55.0-20261212),
with Chrome 159.0.8154.58, Edge 159.0.4402.55, and Firefox 162.0 on Ubuntu 26.04.1 LTS. The Helm
chart is [0.66.0](https://github.com/SeleniumHQ/docker-selenium/releases/tag/selenium-grid-0.66.0).

- [build] Update Selenium Grid 4.55.0 (#3342)
- [build] Update Base dependency versions and chart dependency (#3345)
- K8s gateway api httproute (#3295)
- [chart] Add missing httpRoute values and fix template tests (#3346)
- chart(feature): add extraVolumes, extraVolumeMounts and initContainers to router and distributor (#3253)
- K8s: Hash only the config data in checksum/* pod annotations (#3237)
- [See all changes](https://github.com/SeleniumHQ/docker-selenium/releases)

<br>

We thank all our contributors for their incredible efforts in making Selenium better with every
release. ❤️

For a detailed look at all changes, check out
the [release notes](https://github.com/SeleniumHQ/selenium/releases/tag/selenium-4.55.0).

<br>

## Contributors

**Special shout-out to everyone who helped the Selenium Team get this release out!**

### [Selenium](https://github.com/SeleniumHQ/selenium)

<div class="d-flex justify-content-center">
  <div class="col-11 p-4 bg-transparent">
    <div class="row justify-content-center">
{{< gh-user "https://api.github.com/users/aayushisabharwal" >}}
{{< gh-user "https://api.github.com/users/Abdelrhman-Ellithy" >}}
{{< gh-user "https://api.github.com/users/adityajai119" >}}
{{< gh-user "https://api.github.com/users/AyaanshC" >}}
{{< gh-user "https://api.github.com/users/bblimke" >}}
{{< gh-user "https://api.github.com/users/fuleinist" >}}
{{< gh-user "https://api.github.com/users/manuelsblanco" >}}
{{< gh-user "https://api.github.com/users/Mochxd" >}}
{{< gh-user "https://api.github.com/users/yashp676" >}}
    </div>
  </div>
</div>

### [Selenium Docs & Website](https://github.com/SeleniumHQ/seleniumhq.github.io)

<div class="d-flex justify-content-center">
  <div class="col-11 p-4 bg-transparent">
    <div class="row justify-content-center">
{{< gh-user "https://api.github.com/users/jaduichirag" >}}
{{< gh-user "https://api.github.com/users/TOMASEZARATE" >}}
    </div>
  </div>
</div>

### [Docker Selenium](https://github.com/SeleniumHQ/docker-selenium)

<div class="d-flex justify-content-center">
  <div class="col-11 p-4 bg-transparent">
    <div class="row justify-content-center">
{{< gh-user "https://api.github.com/users/DrFaust92" >}}
{{< gh-user "https://api.github.com/users/shcherbak" >}}
    </div>
  </div>
</div>

### [Selenium Team Members][team]

**Thanks as well to all the team members who contributed to this release:**

<div class="row justify-content-center">
  <div class="col-11 p-4 bg-transparent">
    <div class="row justify-content-center">
{{< gh-user "https://api.github.com/users/alaahong" >}}
{{< gh-user "https://api.github.com/users/AutomatedTester" >}}
{{< gh-user "https://api.github.com/users/bonigarcia" "review" >}}
{{< gh-user "https://api.github.com/users/cgoldberg" >}}
{{< gh-user "https://api.github.com/users/Delta456" >}}
{{< gh-user "https://api.github.com/users/diemol" >}}
{{< gh-user "https://api.github.com/users/iampopovich" >}}
{{< gh-user "https://api.github.com/users/navin772" "review" >}}
{{< gh-user "https://api.github.com/users/pujagani" >}}
{{< gh-user "https://api.github.com/users/rpallavisharma" "review" >}}
{{< gh-user "https://api.github.com/users/titusfortner" >}}
{{< gh-user "https://api.github.com/users/VietND96" >}}
    </div>
  </div>
</div>



Stay tuned for updates by following SeleniumHQ on:

- [Mastodon](https://mastodon.social/@seleniumHQ@fosstodon.org)
- [BlueSky](https://bsky.app/profile/seleniumconf.bsky.social)
- [LinkedIn](https://www.linkedin.com/company/selenium/)
- [Selenium Community YouTube Channel](https://www.youtube.com/@SeleniumHQProject/streams)
- [X (Formerly Twitter)](https://twitter.com/seleniumhq)

Happy automating!

[downloads]: /downloads

[bindings]: /downloads#bindings

[team]: /project/structure
