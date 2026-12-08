// Light/Dark/Auto theme control. The stored value is the MODE
// (light | dark | auto), never the resolved theme. Auto is the
// default and follows the system live via CSS prefers-color-scheme.
(function () {
  "use strict";
  var KEY = "hhihc-theme-mode";
  var MODES = ["light", "dark", "auto"];

  function storedMode() {
    try {
      var value = window.localStorage.getItem(KEY);
      return MODES.indexOf(value) >= 0 ? value : "auto";
    } catch (e) {
      return "auto";
    }
  }

  function apply(mode) {
    document.documentElement.setAttribute("data-theme-mode", mode);
    var buttons = document.querySelectorAll("[data-theme-option]");
    buttons.forEach(function (button) {
      var active = button.getAttribute("data-theme-option") === mode;
      button.setAttribute("aria-pressed", active ? "true" : "false");
    });
  }

  // Apply before first paint where possible (script is in <head>).
  document.documentElement.setAttribute("data-theme-mode", storedMode());

  document.addEventListener("DOMContentLoaded", function () {
    apply(storedMode());
    document.querySelectorAll("[data-theme-option]").forEach(function (button) {
      button.addEventListener("click", function () {
        var mode = button.getAttribute("data-theme-option");
        try {
          window.localStorage.setItem(KEY, mode);
        } catch (e) { /* private mode: theme still applies this visit */ }
        apply(mode);
      });
    });
  });
})();
