// Phase 0 checklist: state lives only in this browser (localStorage).
// No network calls. Export is copy/download/print, initiated by the user.
(function () {
  "use strict";
  var KEY = "hhihc-phase0-checklist-v1";
  var items = Array.prototype.slice.call(document.querySelectorAll(".checklist-item"));
  if (!items.length) return;

  var statusEl = document.getElementById("tool-status");
  var progressText = document.getElementById("progress-text");
  var progressBar = document.getElementById("progress-bar");

  function load() {
    try {
      return JSON.parse(window.localStorage.getItem(KEY)) || {};
    } catch (e) {
      return {};
    }
  }

  function save(state) {
    try {
      window.localStorage.setItem(KEY, JSON.stringify(state));
    } catch (e) {
      announce("Could not save in this browser (storage unavailable).");
    }
  }

  function announce(message) {
    if (statusEl) statusEl.textContent = message;
  }

  function collect() {
    var state = {};
    items.forEach(function (item) {
      var id = item.getAttribute("data-item");
      state[id] = {
        done: item.querySelector('[data-field="done"]').checked,
        status: item.querySelector('[data-field="status"]').value,
        notes: item.querySelector('[data-field="notes"]').value
      };
    });
    return state;
  }

  function refreshProgress(state) {
    var done = items.filter(function (item) {
      return state[item.getAttribute("data-item")] &&
        state[item.getAttribute("data-item")].done;
    }).length;
    progressText.textContent = done + " of " + items.length + " items done";
    progressBar.style.width = items.length ? (done / items.length) * 100 + "%" : "0";
    document.querySelectorAll("[data-group-count]").forEach(function (el) {
      var group = el.closest("details");
      var groupItems = group.querySelectorAll(".checklist-item");
      var groupDone = group.querySelectorAll('[data-field="done"]:checked').length;
      el.textContent = groupDone + " / " + groupItems.length;
    });
    items.forEach(function (item) {
      var entry = state[item.getAttribute("data-item")];
      item.classList.toggle("is-done", Boolean(entry && entry.done));
    });
  }

  function summaryMarkdown(state) {
    var lines = ["# Phase 0 discovery checklist — summary", ""];
    document.querySelectorAll(".checklist-group").forEach(function (group) {
      var heading = group.querySelector("h2");
      lines.push("## " + (heading ? heading.textContent.trim() : "Group"), "");
      group.querySelectorAll(".checklist-item").forEach(function (item) {
        var id = item.getAttribute("data-item");
        var entry = state[id] || { done: false, status: "open", notes: "" };
        var label = item.querySelector(".checklist-main label").textContent.trim();
        lines.push("- [" + (entry.done ? "x" : " ") + "] " + label +
          " (" + entry.status + ")");
        if (entry.notes.trim()) lines.push("  - Notes: " + entry.notes.trim());
      });
      lines.push("");
    });
    return lines.join("\n");
  }

  // Restore saved state.
  var initial = load();
  items.forEach(function (item) {
    var entry = initial[item.getAttribute("data-item")];
    if (!entry) return;
    item.querySelector('[data-field="done"]').checked = Boolean(entry.done);
    item.querySelector('[data-field="status"]').value = entry.status || "open";
    item.querySelector('[data-field="notes"]').value = entry.notes || "";
  });
  refreshProgress(initial);

  items.forEach(function (item) {
    item.addEventListener("input", function () {
      var state = collect();
      save(state);
      refreshProgress(state);
    });
    item.addEventListener("change", function () {
      var state = collect();
      save(state);
      refreshProgress(state);
    });
  });

  document.getElementById("copy-summary").addEventListener("click", function () {
    var text = summaryMarkdown(collect());
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(
        function () { announce("Summary copied to clipboard."); },
        function () { announce("Copy failed; use Download instead."); }
      );
    } else {
      announce("Clipboard unavailable; use Download instead.");
    }
  });

  document.getElementById("download-summary").addEventListener("click", function () {
    var blob = new Blob([summaryMarkdown(collect())], { type: "text/markdown" });
    var url = URL.createObjectURL(blob);
    var link = document.createElement("a");
    link.href = url;
    link.download = "phase-0-checklist-summary.md";
    document.body.appendChild(link);
    link.click();
    link.remove();
    URL.revokeObjectURL(url);
    announce("Summary downloaded.");
  });

  document.getElementById("print-checklist").addEventListener("click", function () {
    window.print();
  });

  document.getElementById("reset-checklist").addEventListener("click", function () {
    if (!window.confirm("Clear every checkbox, status, and note on this checklist?")) return;
    try { window.localStorage.removeItem(KEY); } catch (e) { /* ignore */ }
    items.forEach(function (item) {
      item.querySelector('[data-field="done"]').checked = false;
      item.querySelector('[data-field="status"]').value = "open";
      item.querySelector('[data-field="notes"]').value = "";
    });
    refreshProgress({});
    announce("Checklist reset.");
  });
})();

  // Filter + expand/collapse (view only; never changes saved answers).
  var filterInput = document.getElementById("checklist-filter");
  if (filterInput) {
    filterInput.addEventListener("input", function () {
      var q = filterInput.value.trim().toLowerCase();
      document.querySelectorAll("details.checklist-group").forEach(function (group) {
        var visible = 0;
        group.querySelectorAll(".checklist-item").forEach(function (item) {
          var show = !q || item.textContent.toLowerCase().indexOf(q) !== -1;
          item.hidden = !show;
          if (show) visible += 1;
        });
        group.hidden = visible === 0;
        if (q && visible) group.open = true;
      });
    });
  }
  [["expand-all", true], ["collapse-all", false]].forEach(function (pair) {
    var btn = document.getElementById(pair[0]);
    if (btn) btn.addEventListener("click", function () {
      document.querySelectorAll("details.checklist-group").forEach(function (g) {
        g.open = pair[1];
      });
    });
  });
  window.addEventListener("beforeprint", function () {
    document.querySelectorAll("details.checklist-group").forEach(function (g) {
      g.open = true;
    });
  });
