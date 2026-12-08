import re

import pytest

from hhihc_site.app import PAGES, create_app
from hhihc_site.data import REDIRECTS


@pytest.fixture(scope="module")
def client():
    app = create_app()
    app.config.update(TESTING=True)
    return app.test_client()


def get(client, path):
    response = client.get(path)
    assert response.status_code == 200, path
    return response.get_data(as_text=True)


@pytest.mark.parametrize("path", [p for p, _t, _title in PAGES.values()])
def test_every_page_is_demo_noindex(client, path):
    html = get(client, path)
    assert "Unofficial redesign concept demo" in html
    assert 'name="robots" content="noindex, nofollow"' in html
    assert "Athenity" not in html
    assert "Barelin" not in html


@pytest.mark.parametrize("path", [p for p, _t, _title in PAGES.values()])
def test_accessibility_skeleton(client, path):
    html = get(client, path)
    assert '<html lang="en"' in html
    assert 'class="skip-link" href="#main"' in html
    assert '<main id="main"' in html
    assert html.count("<h1") == 1
    # Heading levels never skip: h1 -> h2 -> h3 at most one step down.
    levels = [int(n) for n in re.findall(r"<h([1-6])[\s>]", html)]
    for prev, cur in zip(levels, levels[1:], strict=False):
        assert cur <= prev + 1, (path, levels)
    # No placeholder links, no health-data form anywhere.
    assert 'href="#"' not in html
    assert "<form" not in html


def test_titles_unique_and_described(client):
    titles = set()
    for path, _t, _title in PAGES.values():
        html = get(client, path)
        title = re.search(r"<title>(.*?)</title>", html).group(1)
        assert title not in titles
        titles.add(title)
        assert 'name="description"' in html
        assert "In-Hom Services" not in title  # current site's typo stays fixed


def test_theme_picker_present_auto_default(client):
    html = get(client, "/")
    # Single icon button + dropdown menu of menuitemradio options.
    assert 'id="theme-button"' in html
    assert 'aria-haspopup="menu"' in html
    assert 'aria-label="Theme: Auto. Change theme"' in html
    for mode in ("light", "dark", "auto"):
        assert f'data-theme-option="{mode}"' in html
    assert 'role="menuitemradio" aria-checked="true" data-theme-option="auto"' in html
    assert html.count('role="menuitemradio"') == 3


def test_brand_logo_from_live_site(client):
    html = get(client, "/")
    assert "static/img/logo.png" in html
    assert client.get("/static/img/logo.png").status_code == 200
    assert client.get("/static/img/favicon.png").status_code == 200


def test_coming_soon_honest_no_loopback(client):
    html = get(client, "/services/")
    for name in (
        "Therapeutic Consultation",
        "Sponsored Residential",
        "Independent Living Supports",
    ):
        assert name in html
    assert "Coming soon" in html
    assert "Licensing status and timeline to be confirmed" in html
    # Footer must not link coming-soon services to the active service page.
    assert html.count("/services/supportive-in-home/") <= 2


def test_nap_flagged_not_silent(client):
    for path in ("/", "/contact/", "/coordinators/"):
        html = get(client, path)
        assert "Confirm the canonical listing in Phase 0" in html


def test_no_intake_form_or_third_party_embeds(client):
    for path, _t, _title in PAGES.values():
        html = get(client, path)
        assert "<iframe" not in html
        assert "googletagmanager" not in html
        assert "123movies" not in html
        assert "embedgooglemap" not in html


@pytest.mark.parametrize("old,new", sorted(REDIRECTS.items()))
def test_redirect_stubs(client, old, new):
    html = get(client, old)
    assert 'http-equiv="refresh"' in html
    assert new in html


def test_sitemap_and_robots(client):
    sitemap = get(client, "/sitemap.xml")
    assert "https://www.hhihc.org/coordinators/" in sitemap
    assert "/phase-0/" not in sitemap
    robots = get(client, "/robots.txt")
    assert "Disallow: /" in robots


def test_404(client):
    response = client.get("/no-such-page/")
    assert response.status_code == 404
    assert "Page not found" in response.get_data(as_text=True)


def test_about_uses_org_wording_and_named_leadership(client):
    html = client.get("/about/").get_data(as_text=True)
    assert "Mission statement" in html
    assert "person-centered care" in html
    assert "Service philosophy" in html
    assert "power over their own life" in html
    assert "Mohammad Malik" in html
    assert "Program Director" in html
    # Direct email is not published without his OK (Phase 0).
    assert "mo@hhihc.org" not in html


def test_motion_is_reduced_motion_safe(client):
    css = client.get("/static/css/site.css").get_data(as_text=True)
    assert "prefers-reduced-motion: reduce" in css
    assert ".reveal { opacity: 1 !important" in css
    js = client.get("/static/js/reveal.js").get_data(as_text=True)
    assert "prefers-reduced-motion" in js
    assert "fetch(" not in js and "XMLHttpRequest" not in js
    home = client.get("/").get_data(as_text=True)
    assert 'class="hero-copy"' in home


def test_external_links_open_new_tab(client):
    for path in ("/", "/about/", "/services/", "/contact/"):
        html = get(client, path)
        for tag in re.findall(r'<a href="https?://[^>]+>', html):
            assert 'target="_blank"' in tag, (path, tag)
            assert 'rel="noopener noreferrer"' in tag, (path, tag)
