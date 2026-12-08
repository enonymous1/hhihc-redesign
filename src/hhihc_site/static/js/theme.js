// Light/Dark/Auto theme control: single icon button + dropdown menu
// (sun / moon / half-circle, checkmark on the active mode), matching
// the maintainer's jpl-dev picker. The stored value is the MODE
// (light | dark | auto), never the resolved theme. Auto is the
// default and follows the system live via CSS prefers-color-scheme.
(function () {
  "use strict";
  var KEY = "hhihc-theme-mode";
  var MODES = ["light", "dark", "auto"];
  var LABELS = { light: "Light", dark: "Dark", auto: "Auto" };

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
    document.querySelectorAll("[data-theme-option]").forEach(function (item) {
      var active = item.getAttribute("data-theme-option") === mode;
      item.setAttribute("aria-checked", active ? "true" : "false");
    });
    var button = document.getElementById("theme-button");
    if (button) {
      button.setAttribute(
        "aria-label",
        "Theme: " + LABELS[mode] + ". Change theme"
      );
    }
  }

  // Apply before first paint where possible (script is in <head>).
  document.documentElement.setAttribute("data-theme-mode", storedMode());

  document.addEventListener("DOMContentLoaded", function () {
    apply(storedMode());
    var button = document.getElementById("theme-button");
    var menu = document.getElementById("theme-menu");
    if (!button || !menu) return;
    var items = Array.prototype.slice.call(
      menu.querySelectorAll("[data-theme-option]")
    );

    function openMenu(focusActive) {
      menu.hidden = false;
      button.setAttribute("aria-expanded", "true");
      if (focusActive) {
        var active = items.filter(function (item) {
          return item.getAttribute("aria-checked") === "true";
        })[0];
        (active || items[0]).focus();
      }
    }

    function closeMenu(refocus) {
      menu.hidden = true;
      button.setAttribute("aria-expanded", "false");
      if (refocus) button.focus();
    }

    button.addEventListener("click", function () {
      if (menu.hidden) {
        openMenu(false);
      } else {
        closeMenu(false);
      }
    });

    button.addEventListener("keydown", function (event) {
      if (event.key === "ArrowDown" || event.key === "ArrowUp") {
        event.preventDefault();
        openMenu(true);
      }
    });

    items.forEach(function (item, index) {
      item.addEventListener("click", function () {
        var mode = item.getAttribute("data-theme-option");
        try {
          window.localStorage.setItem(KEY, mode);
        } catch (e) { /* private mode: theme still applies this visit */ }
        apply(mode);
        closeMenu(true);
      });
      item.addEventListener("keydown", function (event) {
        if (event.key === "Escape") {
          event.preventDefault();
          closeMenu(true);
        } else if (event.key === "ArrowDown") {
          event.preventDefault();
          items[(index + 1) % items.length].focus();
        } else if (event.key === "ArrowUp") {
          event.preventDefault();
          items[(index - 1 + items.length) % items.length].focus();
        } else if (event.key === "Home") {
          event.preventDefault();
          items[0].focus();
        } else if (event.key === "End") {
          event.preventDefault();
          items[items.length - 1].focus();
        } else if (event.key === "Tab") {
          closeMenu(false);
        }
      });
    });

    document.addEventListener("click", function (event) {
      if (!menu.hidden && !event.target.closest(".theme-picker")) {
        closeMenu(false);
      }
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && !menu.hidden) closeMenu(true);
    });
  });
})();
