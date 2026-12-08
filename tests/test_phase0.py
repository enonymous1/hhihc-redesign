import re

import pytest

from hhihc_site.app import create_app
from hhihc_site.phase0 import GROUPS, all_items


@pytest.fixture(scope="module")
def client():
    app = create_app()
    app.config.update(TESTING=True)
    return app.test_client()


def test_item_ids_unique_and_grouped():
    items = all_items()
    ids = [item_id for _g, item_id, _label in items]
    assert len(ids) == len(set(ids))
    assert len(GROUPS) >= 6
    assert len(items) >= 30


def test_exit_gate_items_present():
    ids = {item_id for _g, item_id, _label in all_items()}
    # Phase 0 exit gate: admin access, canonical NAP, service status,
    # intake policy.
    assert {
        "workspace-admin",
        "canonical-address",
        "canonical-phone",
        "therapeutic-status",
        "form-policy",
        "hipaa",
    } <= ids


def test_checklist_page_renders_every_item_with_controls(client):
    html = client.get("/phase-0/").get_data(as_text=True)
    for _group, item_id, _label in all_items():
        assert f'id="done-{item_id}"' in html
        assert f'id="status-{item_id}"' in html
        assert f'id="notes-{item_id}"' in html
        assert f'for="done-{item_id}"' in html
    for control in (
        "copy-summary",
        "download-summary",
        "print-checklist",
        "reset-checklist",
        "progress-text",
        "progress-bar",
    ):
        assert f'id="{control}"' in html
    assert "localStorage" in html  # stated to the user, not hidden
    assert "nothing is sent anywhere" in html


def test_checklist_js_has_no_network_calls(client):
    js = client.get("/static/js/checklist.js").get_data(as_text=True)
    for forbidden in ("fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket"):
        assert forbidden not in js
    assert "hhihc-phase0-checklist-v1" in js


def test_theme_js_stores_mode_not_resolved(client):
    js = client.get("/static/js/theme.js").get_data(as_text=True)
    assert "hhihc-theme-mode" in js
    assert "matchMedia" not in js  # auto resolves in CSS, live


def test_css_accessibility_rules(client):
    css = client.get("/static/css/site.css").get_data(as_text=True)
    assert ":focus-visible" in css
    assert "prefers-reduced-motion" in css
    assert "prefers-color-scheme: dark" in css
    assert re.search(r"outline:\s*none", css) is None


def test_local_only_docs_are_gitignored():
    from pathlib import Path

    gitignore = (Path(__file__).parent.parent / ".gitignore").read_text()
    for name in ("current-site-audit.md", "phase-0.md", "launch-checklist.md", "brochure-notes.md"):
        assert f"docs/{name}" in gitignore


def test_every_item_has_a_why():
    from hhihc_site.phase0 import WHY

    ids = {item_id for _g, item_id, _label in all_items()}
    assert set(WHY) == ids
    assert all(len(text) > 30 for text in WHY.values())
