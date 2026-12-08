"""Flask app factory: front-of-house demo pages, frozen to static.

Demo guardrails baked in: every page carries an unofficial-concept
banner and a noindex robots meta, robots.txt disallows everything,
and there is no form collecting health or referral details anywhere.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from flask import Flask, Response, abort, render_template, url_for

from . import __version__
from .data import (
    ACTIVE_SERVICE,
    COMING_SOON,
    JOBS,
    LEADERSHIP,
    MISSION,
    NAV,
    PHILOSOPHY,
    REDIRECTS,
    REFERRAL_STEPS,
    SITE,
    VALUES,
)
from .phase0 import GROUPS, WHY

PAGES = {
    "home": ("/", "home.html", "High Hopes In-Home Care — DD Waiver In-Home Support in Virginia"),
    "about": ("/about/", "about.html", "About — High Hopes In-Home Care"),
    "services": ("/services/", "services.html", "Services — High Hopes In-Home Care"),
    "service_detail": (
        "/services/supportive-in-home/",
        "service_detail.html",
        "DD Waiver Supportive In-Home Services — High Hopes In-Home Care",
    ),
    "families": ("/families/", "families.html", "For Families — High Hopes In-Home Care"),
    "coordinators": (
        "/coordinators/",
        "coordinators.html",
        "For Support Coordinators: Eligibility and Referrals — High Hopes In-Home Care",
    ),
    "careers": ("/careers/", "careers.html", "Careers — High Hopes In-Home Care"),
    "contact": ("/contact/", "contact.html", "Contact — High Hopes In-Home Care"),
    "privacy": ("/privacy/", "privacy.html", "Privacy — High Hopes In-Home Care"),
    "phase0": ("/phase-0/", "phase0.html", "Phase 0 Discovery Checklist — Redesign Working Tool"),
}

DESCRIPTIONS = {
    "home": "Personalized DD waiver (FIS/CL) supportive in-home services in Virginia.",
    "about": "Person-centered DD waiver in-home support: mission, values, and approach.",
    "services": "DD Waiver Supportive In-Home Services, plus honestly-labeled upcoming services.",
    "service_detail": "Eligibility and focus areas for Supportive In-Home Services (FIS/CL).",
    "families": "What in-home support looks like for individuals and families, and how to start.",
    "coordinators": "Eligibility checklist and referral steps for DD support coordinators.",
    "careers": "Open roles at High Hopes In-Home Care and how to apply.",
    "contact": "Phone, email, and office address for High Hopes In-Home Care.",
    "privacy": "Privacy note for this redesign concept demo.",
    "phase0": "Interactive Phase 0 discovery checklist. Answers stay in your browser.",
}


def _schema() -> str:
    """LocalBusiness JSON-LD. Demo values; confirm NAP in Phase 0."""
    payload = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": SITE["legal_name"],
        "slogan": SITE["tagline"],
        "telephone": SITE["phone_display"],
        "email": SITE["email"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "1701 Fall Hill Ave, Suite 102",
            "addressLocality": "Fredericksburg",
            "addressRegion": "VA",
            "postalCode": "22401",
            "addressCountry": "US",
        },
    }
    return json.dumps(payload, indent=2)


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["FREEZER_DESTINATION"] = "../../site"
    app.config["FREEZER_RELATIVE_URLS"] = True

    @app.context_processor
    def inject_globals() -> dict:
        return {
            "site": SITE,
            "nav": NAV,
            "version": __version__,
            # Cache-buster: changes whenever the stylesheet does, so a
            # browser never pairs new HTML with stale CSS/JS.
            "asset_v": int(
                (Path(__file__).parent / "static/css/site.css").stat().st_mtime
            ),
            "year": date.today().year,
            "schema_json": _schema(),
        }

    def render(page: str) -> str:
        _, template, title = PAGES[page]
        return render_template(
            template,
            page=page,
            title=title,
            description=DESCRIPTIONS[page],
            values=VALUES,
            service=ACTIVE_SERVICE,
            coming_soon=COMING_SOON,
            referral_steps=REFERRAL_STEPS,
            jobs=JOBS,
            groups=GROUPS,
            why=WHY,
            mission=MISSION,
            philosophy=PHILOSOPHY,
            leadership=LEADERSHIP,
        )

    for page, (path, _template, _title) in PAGES.items():
        app.add_url_rule(path, endpoint=page, view_func=lambda p=page: render(p))

    # Old .php URLs: redirect stubs in the frozen demo (meta refresh +
    # canonical + a real link). Production must serve true 301s; see
    # docs/redirects.md. Relative target keeps the demo working under
    # a GitHub Pages project subpath.
    def redirect_stub(target: str) -> str:
        depth = 0  # old URLs sit at the site root
        href = ("../" * depth) + target.lstrip("/")
        if target == "/":
            href = "./"
        return render_template("redirect.html", target=target, href=href)

    for old, new in REDIRECTS.items():
        endpoint = "redirect_" + old.strip("/").replace(".", "_").replace("-", "_")
        app.add_url_rule(old, endpoint=endpoint, view_func=lambda t=new: redirect_stub(t))

    @app.route("/sitemap.xml")
    def sitemap() -> Response:
        # Demo is noindex; the sitemap documents the production shape
        # and is only submitted after launch decisions in Phase 0.
        urls = "".join(
            f"  <url><loc>https://www.hhihc.org{path}</loc></url>\n"
            for path, _t, _title in PAGES.values()
            if path != "/phase-0/"
        )
        body = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"{urls}</urlset>\n"
        )
        return Response(body, mimetype="application/xml")

    @app.route("/robots.txt")
    def robots() -> Response:
        body = (
            "# Unofficial redesign demo: keep crawlers out entirely.\n"
            "# Production robots.txt replaces this at launch.\n"
            "User-agent: *\n"
            "Disallow: /\n"
        )
        return Response(body, mimetype="text/plain")

    @app.errorhandler(404)
    def not_found(_error):
        return (
            render_template(
                "404.html",
                page="404",
                title="Page not found — High Hopes In-Home Care",
                description="That page does not exist in this redesign demo.",
            ),
            404,
        )

    @app.route("/404.html")
    def not_found_page() -> str:
        # Frozen-Flask needs a real route to emit 404.html for Pages.
        return render_template(
            "404.html",
            page="404",
            title="Page not found — High Hopes In-Home Care",
            description="That page does not exist in this redesign demo.",
        )

    app.jinja_env.globals["url_for"] = url_for
    _ = abort  # imported for route authors; keeps linters honest
    return app
