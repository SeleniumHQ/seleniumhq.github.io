// Shared sign-in state for the Loadable Component example pages.
// A cookie holds the signed-in user, so pages can require sign-in.
const SESSION_COOKIE = "loadable_component_user";
const SESSION_PATH = "/test-pages/loadable-component/";

function signedInUser() {
  const match = document.cookie.match(new RegExp("(?:^|; )" + SESSION_COOKIE + "=([^;]*)"));
  return match ? decodeURIComponent(match[1]) : null;
}

function signIn(user) {
  document.cookie = SESSION_COOKIE + "=" + encodeURIComponent(user) + "; path=" + SESSION_PATH;
}

function signOut() {
  document.cookie = SESSION_COOKIE + "=; path=" + SESSION_PATH + "; max-age=0";
}

function loginUrl() {
  return SESSION_PATH + "login.html?return=" + encodeURIComponent(location.href);
}

// Sends visitors who are not signed in to the login page.
function requireSignIn() {
  if (!signedInUser()) {
    location.replace(loginUrl());
  }
}

// Shows who is signed in, or a sign-in link, in the page header.
function renderSessionHeader() {
  const header = document.getElementById("session");
  const user = signedInUser();
  if (user) {
    header.innerHTML =
      '<span id="multilogin-dropdown">Signed in as <strong></strong></span> ' +
      '<a id="sign-out" href="#">Sign out</a>';
    header.querySelector("strong").textContent = user;
    document.getElementById("sign-out").addEventListener("click", (e) => {
      e.preventDefault();
      signOut();
      location.reload();
    });
  } else {
    header.innerHTML = '<a id="sign-in" href="' + loginUrl() + '">Sign in</a>';
  }
}

document.addEventListener("DOMContentLoaded", renderSessionHeader);
// Pages restored from the back/forward cache show the current session.
window.addEventListener("pageshow", (e) => {
  if (e.persisted) {
    renderSessionHeader();
  }
});
