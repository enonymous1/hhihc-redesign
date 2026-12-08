"""Content data for the redesign demo.

Everything here is paraphrased from the public hhihc.org site and the
2026-12-07 review dossier. Wording about
waiver eligibility and services needs client approval before any
production launch; nothing here adds a service or a licensing claim
that the current site does not already make.
"""

from __future__ import annotations

SITE = {
    "name": "High Hopes In-Home Care",
    "legal_name": "High Hopes In-Home Care, LLC",
    "tagline": "Changing lives together.",
    "hero_line": (
        "Empowering independence through personalized support for "
        "individuals with intellectual and developmental disabilities."
    ),
    # As listed on the current site's contact page. Phase 0 must confirm
    # the canonical address/phone before launch: public records also
    # show 515 Decatur Rd, Stafford, VA 22554 and (540) 212-4115.
    "phone_display": "(540) 212-4125",
    "phone_href": "tel:+15402124125",
    "email": "info@hhihc.org",
    "careers_email": "careers@hhihc.org",
    "address_lines": ["1701 Fall Hill Ave, Suite 102", "Fredericksburg, VA 22401"],
    "nap_flag": (
        "Address and phone above are as listed on the current website. "
        "Public records also show a Stafford address and a number ending "
        "4115. Confirm the canonical listing in Phase 0 before launch."
    ),
}

NAV = [
    ("home", "Home", "/"),
    ("about", "About", "/about/"),
    ("services", "Services", "/services/"),
    ("families", "For Families", "/families/"),
    ("coordinators", "For Coordinators", "/coordinators/"),
    ("careers", "Careers", "/careers/"),
    ("contact", "Contact", "/contact/"),
]

# Program goals, in the organization's own brochure wording.
VALUES = [
    (
        "Personalized activities and supports",
        "Provide activities and supports that best meet each individual's "
        "personal preferences and interests.",
    ),
    (
        "Community resources",
        "Create and connect with community resources that provide various "
        "opportunities for individuals to live meaningful lives.",
    ),
    (
        "Support and empowerment",
        "Make a difference for our individuals and their families through support and empowerment.",
    ),
]

MISSION = (
    "High Hopes In-Home Care, LLC was founded under the principles of "
    "person-centered care, empowering independence and individuality, and "
    "supporting their connections with family and community. Our team is "
    "built with a foundation of serving others, and our leadership "
    "understands serving the community requires supporting our staff."
)

PHILOSOPHY = [
    "High Hopes In-Home Care, LLC understands every person has power over "
    "their own life. Some of us need support to exercise that power and we "
    "deserve to be heard and supported.",
    "Individuals under our care are treated with respect, and kindness, and "
    "have their needs met to the best of our ability. Some of us are able "
    "and willing; some are unable but willing; but even those who are "
    "unable and unwilling are deserving of respect and patience.",
    "High Hopes In-Home Care, LLC recognizes the importance of family and "
    "system involvement. We respect and support all at the table.",
]

# Named on the organization's business card (supplied 2026-12-07).
# Spelling "Mohammad" per the card; the state directory says "Mohammed".
# Publishing a direct email needs his OK: Phase 0 item.
LEADERSHIP = [
    {"name": "Mohammad Malik", "title": "Program Director"},
]

ACTIVE_SERVICE = {
    "name": "DD Waiver Supportive In-Home Services",
    "url": "/services/supportive-in-home/",
    "summary": (
        "Personalized in-home support under Virginia's Family & Individual "
        "Supports (FIS) and Community Living (CL) waivers, supplementing "
        "the supports already in place at home."
    ),
    "eligibility": [
        "A primary diagnosis of developmental disability.",
        "An FIS or CL waiver has been granted.",
        "The person lives in their own home or their family home.",
        (
            "The service includes a skill-building component: acquiring, "
            "retaining, or improving self-help, socialization, and adaptive "
            "skills for community living."
        ),
    ],
    "focuses": [
        "Training and support for activities of daily living and independent living skills",
        "Assistance with personal care tasks",
        "Light household tasks and homemaking, such as food preparation and laundry",
        "Understanding and using community resources",
        "Monitoring health, nutrition, and physical condition",
        "Adapting to home and community environments",
        "Managing financial and personal affairs",
        "Health and safety awareness",
        "Coordinating transportation to community events, where possible",
        "Community involvement, budgeting, healthy meals, shopping, medication "
        "education, and social engagement",
    ],
}

# Honest status only. No licensing claim, no timeline, no loop-back link.
COMING_SOON = [
    {
        "name": "Therapeutic Consultation",
        "status": "Announced on the current site as coming soon. "
        "Licensing status and timeline to be confirmed in Phase 0.",
    },
    {
        "name": "Sponsored Residential",
        "status": "Announced on the current site as coming soon. "
        "Licensing status and timeline to be confirmed in Phase 0.",
    },
    {
        "name": "Independent Living Supports",
        "status": "Announced on the current site as coming soon. "
        "Licensing status and timeline to be confirmed in Phase 0.",
    },
]

REFERRAL_STEPS = [
    (
        "Check eligibility",
        "Confirm the person has a primary developmental disability diagnosis "
        "and an FIS or CL waiver, and lives in their own or family home.",
    ),
    (
        "Call or email",
        "Support coordinators: call or text (540) 212-4125, or email "
        "info@hhihc.org, for how to complete and submit a referral. "
        "Please do not send health details through a web form; there is "
        "deliberately no intake form on this site.",
    ),
    (
        "Agree next steps together",
        "High Hopes confirms what is needed, discusses fit and timing, and "
        "agrees the person-centered next steps with the individual, family, "
        "and support coordinator.",
    ),
]

# Careers postings are data, not hard-coded page copy: add/remove a dict
# here and the careers page updates at build time. Posting below mirrors
# the current site (checked 2026-12-07); confirm it is still open and
# the pay/hours are current before launch.
JOBS = [
    {
        "title": "Behavior Technician",
        "type": "Full-time",
        "pay": "From $18.00 per hour (as listed on the current site)",
        "hours": "40-50 hours per week; day, evening, night, and weekend shifts",
        "location": "Field-based, in individuals' homes and communities",
        "summary": (
            "Direct support for individuals with intellectual and "
            "developmental disabilities in their homes and communities."
        ),
        "duties": [
            "Support individuals in their home with daily living (ADL/IADL) tasks",
            "Transport individuals to appointments, meetings, and community activities",
            "Support community engagement, coaching, and social activities",
            "Follow the individual service plan and document progress",
            "Work with the treatment team on consistent support strategies",
            "Report changes or concerns in behavior or progress",
        ],
        "requirements": [
            "Experience with intellectual/developmental disabilities preferred",
            "High school diploma",
            "Appropriate transportation",
            "Ability to pass a background check",
            "Comfort with cell phones, electronic records, and smartphone apps",
        ],
        "benefits": [
            "Health, dental, and vision insurance",
            "Flexible schedule",
            "Professional development assistance",
        ],
    },
]

# Old .php URL -> new path. The frozen demo serves a redirect stub at
# each old path; production must serve real 301s (see docs/redirects.md).
REDIRECTS = {
    "/index.php": "/",
    "/about-us.php": "/about/",
    "/services.php": "/services/",
    "/services-DD_Waiver-Supportive_In-Home_Services.php": "/services/supportive-in-home/",
    "/admissions.php": "/coordinators/",
    "/join-our-team.php": "/careers/",
    "/contact-us.php": "/contact/",
    "/privacy-policy.php": "/privacy/",
}
