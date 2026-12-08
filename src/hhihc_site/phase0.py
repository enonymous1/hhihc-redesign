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
                "photo-licenses",
                "License/consent records for the brochure/website stock "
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
                "Publish an accessibility statement with a contact for accommodation requests?",
            ),
            (
                "license-decision",
                "Code/content license for the new site decided (see LICENSE-DECISION.md)?",
            ),
        ],
    },
]


def all_items() -> list[tuple[str, str, str]]:
    """(group_id, item_id, label) for every checklist item."""
    return [(group["id"], item_id, label) for group in GROUPS for item_id, label in group["items"]]


# Why each question matters, shown under the item so the discovery
# conversation can explain itself without a separate briefing doc.
WHY = {
    "workspace-admin": (
        "Email, Drive, and account recovery all hang off this; without it, "
        "nothing else can be secured or handed over."
    ),
    "domain-admin": (
        "DNS changes at launch (and renewals before expiry in 2027) need this "
        "account; a lapsed domain takes email down with it."
    ),
    "hosting": (
        "Determines how the new site deploys, what the old template costs, and "
        "whether redirects/HTTPS are even configurable."
    ),
    "vendor": (
        "Avoids stepping on an existing contract and reveals who built the "
        "current site and holds its assets."
    ),
    "analytics-access": (
        "A GA4 tag already runs on every page; if nobody owns it, traffic history "
        "is being collected for someone unknown."
    ),
    "gbp": (
        "Google Business Profile drives local search and Maps; an unclaimed or "
        "wrong listing misdirects families and referrals."
    ),
    "workspace-plan": (
        "Right-sizing saves money every month; a naming convention keeps staff "
        "email professional and predictable."
    ),
    "google-voice": (
        "If 4125 is Google Voice, texting, voicemail transcription, and call "
        "routing are already available to configure."
    ),
    "canonical-address": (
        "Site, brochure, SCC, NPPES, and directories currently disagree; families "
        "and coordinators need one true address."
    ),
    "canonical-phone": (
        "Two numbers in public records means missed referrals; the card and site "
        "support 4125, NPPES says 4115."
    ),
    "listings-align": (
        "Consistent listings are a local-SEO and trust signal; mismatches look "
        "like a different or defunct business."
    ),
    "hours": (
        "Publishing hours sets expectations for calls and visits; wrong or "
        "missing hours create friction at first contact."
    ),
    "texting": (
        "The site invites texts; if the number cannot receive them, families text "
        "into a void and assume no one cares."
    ),
    "therapeutic-status": (
        "Publishing an unlicensed service as available risks regulatory trouble "
        "and disappointed referrals."
    ),
    "sponsored-status": (
        "Residential services carry heavier licensing; status decides whether "
        "this is marketing or a liability."
    ),
    "independent-status": (
        "Same licensing question; the current site describes it as DBHDS- "
        "licensed, which must be verified before repeating."
    ),
    "publishable-timeline": (
        "A safe timeline builds a waitlist; a guessed one creates promises the "
        "org may not keep."
    ),
    "eligibility-wording": (
        "Eligibility copy decides who self-selects in or out; client-approved "
        "wording prevents wrong referrals."
    ),
    "service-area": (
        "Directory lists a huge area; publishing only staffed localities avoids "
        "referrals that cannot be served."
    ),
    "languages": (
        "Families search in their language; Farsi support, if real, is a "
        "differentiator worth publishing accurately."
    ),
    "referral-flow": (
        "The site must mirror the real process, or coordinators will work around "
        "it and referrals stall."
    ),
    "form-policy": (
        "Referral data is health-adjacent; a form is a compliance decision, not a "
        "design preference."
    ),
    "submission-home": (
        "Where data lands, who sees it, and retention decide whether a form is "
        "safe to offer at all."
    ),
    "hipaa": (
        "Existing intake systems or BAA limits may dictate integration instead of "
        "building anything new."
    ),
    "response-time": (
        "A promised response time coordinators can rely on is a competitive "
        "advantage; an unkept one is worse than none."
    ),
    "scheduling": (
        "Mandated systems stay; discretionary ones are where a staff tool could "
        "actually help."
    ),
    "timekeeping": (
        "EVV is typically mandated for Medicaid services; knowing the system "
        "prevents duplicate entry."
    ),
    "mileage": (
        "Mileage is reimbursement money; the current process shows where staff "
        "lose time or dollars."
    ),
    "training-records": (
        "Credential expiry is a compliance risk; where records live decides if "
        "reminders can be automated."
    ),
    "client-docs": (
        "Client records are the highest-risk data; they never move without a "
        "compliance-led decision."
    ),
    "classroom": (
        "If training already runs in Google Classroom, build around it instead of "
        "replacing it."
    ),
    "brand-assets": (
        "Source logo/font files keep print and web consistent; the demo currently "
        "reuses the live-site logo."
    ),
    "photography": "Real team photos build trust stock cannot; consent protects staff and clients.",
    "photo-licenses": (
        "Most current photos are paid stock or unidentified; receipts or "
        "replacements avoid infringement claims."
    ),
    "publish-leadership": (
        "Named leadership builds credibility; direct email needs the person's "
        "explicit OK first."
    ),
    "leadership": (
        "Who is public-facing, with consent, shapes the About page and "
        "press/referral trust."
    ),
    "testimonials": (
        "Consented stories persuade families; invented or unconsented ones are a "
        "legal and ethical risk."
    ),
    "social-profiles": (
        "Profiles people find first must be controlled and current, or they "
        "undermine the new site."
    ),
    "brochure-align": (
        "Print and web disagreeing on address/phone confuses exactly the people "
        "holding the pamphlet."
    ),
    "approver": "One named approver prevents launch delays and conflicting edits.",
    "maintainer": (
        "A site nobody maintains goes stale like the current one; posting cadence "
        "sets the update process."
    ),
    "careers-current": (
        "Stale pay/hours in a posting wastes applicants' time and creates offer "
        "disputes."
    ),
    "analytics-decision": (
        "Measure what matters (referrals, applications) without collecting more "
        "than needed."
    ),
    "cookie-decision": (
        "No analytics may mean no banner; fewer interruptions and simpler "
        "compliance."
    ),
    "dns-plan": "Web records only, MX untouched: the launch must never break email.",
    "redirect-verify": (
        "Old .php links live in directories and bookmarks; 301s preserve that "
        "traffic and SEO."
    ),
    "seo-targets": (
        "Services + hiring searches in Fredericksburg/Culpeper are where families "
        "and applicants actually look."
    ),
    "collateral": (
        "Pamphlets where referrals originate beat pamphlets in a drawer; mail-out "
        "can target ZIPs."
    ),
    "accessibility-statement": (
        "Signals welcome to disabled visitors and gives accommodation requests a "
        "clear path."
    ),
    "license-decision": (
        "Who owns the code/content decides future vendor freedom; decide before "
        "launch, not after."
    ),
}
