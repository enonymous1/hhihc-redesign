"""Phase 0 discovery checklist items, grouped by theme.

Source: hhihc-review/PHASING.md (Phase 0) and REPORT.md section 8.
Each item is a question to answer with the client, not an assumption.
The checklist page stores answers only in the visitor's browser.
"""

from __future__ import annotations

GROUPS = [
    {
        "id": "access",
        "title": "Access and ownership",
        "intro": "Who controls what today. Regaining admin access is step zero "
        "if a vendor holds it.",
        "items": [
            ("workspace-admin", "Who holds the Google Workspace admin account?"),
            (
                "domain-admin",
                "Who holds the Squarespace Domains / registrar account for hhihc.org?",
            ),
            ("hosting", "Who hosts the current PHP site, and on what plan?"),
            ("vendor", "Is there an existing web vendor relationship or contract?"),
            (
                "analytics-access",
                "Is there Google Analytics / Search Console access, and who owns it? "
                "(A GA4 tag is present on the current site.)",
            ),
            ("gbp", "Is there a Google Business Profile, and who controls it?"),
            (
                "workspace-plan",
                "Google Workspace plan/pricing right-sized? Email naming "
                "convention for staff (e.g. first initial + last name)?",
            ),
            (
                "google-voice",
                "Is (540) 212-4125 a Google Voice number? Voicemail setup, "
                "multiple inboxes, emergency line?",
            ),
        ],
    },
    {
        "id": "nap",
        "title": "Canonical name, address, phone",
        "intro": "One listing everywhere: site, SCC, NPPES, directories, Google Business Profile.",
        "items": [
            (
                "canonical-address",
                "Canonical address: 1701 Fall Hill Ave Ste 102, Fredericksburg "
                "(site/lease) or 515 Decatur Rd, Stafford (SCC/NPPES/directory)?",
            ),
            (
                "canonical-phone",
                "Canonical phone: (540) 212-4125 (site/directory) or (540) 212-4115 (NPPES)?",
            ),
            (
                "listings-align",
                "Should SCC, NPPES, My Life My Community, and Google listings "
                "be updated to match the canonical listing?",
            ),
            ("hours", "Public office hours, if any should be published?"),
            (
                "texting",
                "Can the published number actually receive texts? The demo "
                "says 'call or text' because the current site does.",
            ),
        ],
    },
    {
        "id": "services",
        "title": "Services and licensing",
        "intro": "What may be published, word for word. No licensing claim without confirmation.",
        "items": [
            (
                "therapeutic-status",
                "Therapeutic Consultation: licensed, in progress, or aspirational?",
            ),
            ("sponsored-status", "Sponsored Residential: licensed, in progress, or aspirational?"),
            (
                "independent-status",
                "Independent Living Supports: licensed, in progress, or aspirational?",
            ),
            (
                "publishable-timeline",
                "Is there a timeline for any coming-soon service that is safe to publish?",
            ),
            (
                "eligibility-wording",
                "Client-approved wording for waiver eligibility and service descriptions?",
            ),
            ("service-area", "Confirmed service area / localities actually staffed today?"),
            (
                "languages",
                "Languages and accommodations to publish (directory lists English and Farsi)?",
            ),
        ],
    },
    {
        "id": "intake",
        "title": "Referrals and intake policy",
        "intro": "Referral data is health-adjacent. Decide deliberately; "
        "the default stays phone/email.",
        "items": [
            ("referral-flow", "How do referrals actually flow today, step by step?"),
            ("form-policy", "May a web form collect anything? If so, exactly what fields?"),
            (
                "submission-home",
                "Where would submissions go, who can access them, and for how long?",
            ),
            (
                "hipaa",
                "Any HIPAA / BAA constraints or an existing intake system to integrate with?",
            ),
            ("response-time", "What response time can be promised to coordinators and families?"),
        ],
    },
    {
        "id": "systems",
        "title": "Current systems (before any back-office talk)",
        "intro": "What is mandated by DBHDS/DMAS vs discretionary. Phase 2 depends on this map.",
        "items": [
            ("scheduling", "Scheduling: what system, and is it mandated?"),
            ("timekeeping", "Timekeeping / EVV: what system, and is it mandated?"),
            ("mileage", "Mileage tracking: what system?"),
            ("training-records", "Training and credential records: where do they live?"),
            ("classroom", "Google Classroom: in use for training? Fits all needs?"),
            (
                "client-docs",
                "Client documentation: what system? (Never moves into a custom tool "
                "without a Phase 3 compliance decision.)",
            ),
        ],
    },
    {
        "id": "content",
        "title": "Content, brand, and maintenance",
        "intro": "Assets and approvers, so launch content is real and keepable.",
        "items": [
            ("brand-assets", "Logo files, brand colors, and fonts available?"),
            ("photography", "Real team/office photography usable with consent?"),
            (
                "photo-licences",
                "Licence/consent records for the brochure/website stock "
                "photos, or designer source files? Print use does not "
                "automatically transfer to a new website.",
            ),
            (
                "publish-leadership",
                "Publish named leadership (e.g. Program Director) and any "
                "direct email, with their OK? Confirm name spelling.",
            ),
            ("leadership", "Named leadership/staff to publish, with consent?"),
            ("testimonials", "Testimonials or outcomes that may be published, with consent?"),
            ("approver", "Who approves content before launch?"),
            (
                "maintainer",
                "Who maintains the site after launch, and how often do job postings change?",
            ),
            (
                "social-profiles",
                "Social profiles (Facebook, LinkedIn, Indeed company page): "
                "which exist, who controls them, link from the site?",
            ),
            (
                "brochure-align",
                "Brochure reprint aligned with the canonical address/phone "
                "and any new service status?",
            ),
            (
                "careers-current",
                "Is the Behavior Technician posting still open, at the listed pay/hours?",
            ),
        ],
    },
    {
        "id": "launch",
        "title": "Launch decisions",
        "intro": "The Phase 1 exit gate: approved content, verified redirects, template retired.",
        "items": [
            (
                "analytics-decision",
                "Analytics decision: keep GA4, change it, or none? Consent handling?",
            ),
            ("cookie-decision", "Is a cookie banner still needed once analytics is decided?"),
            (
                "dns-plan",
                "DNS change limited to web records only, email/MX untouched: agreed and scheduled?",
            ),
            ("redirect-verify", "301 redirect map verified live for every old .php URL?"),
            (
                "seo-targets",
                "SEO targets agreed: services + hiring searches, "
                "Fredericksburg/Culpeper areas and ZIPs (22401, 22701)?",
            ),
            (
                "collateral",
                "Pamphlet/business-card distribution: where referrals "
                "actually come from, physical mail-out option?",
            ),
            (
                "accessibility-statement",
                "Publish an accessibility statement with a contact for "
                "accommodation requests?",
            ),
            (
                "license-decision",
                "Code/content licence for the new site decided (see LICENSE-DECISION.md)?",
            ),
        ],
    },
]


def all_items() -> list[tuple[str, str, str]]:
    """(group_id, item_id, label) for every checklist item."""
    return [(group["id"], item_id, label) for group in GROUPS for item_id, label in group["items"]]
