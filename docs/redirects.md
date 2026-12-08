# Redirect map: old .php URLs to the redesign

Every URL the current site serves must land somewhere sensible after
launch. Search engines, directories, and printed material may link to
any of these, especially the service-detail page.

| Old URL | New path | Notes |
|---|---|---|
| `/` and `/index.php` | `/` | Home |
| `/about-us.php` | `/about/` | |
| `/services.php` | `/services/` | |
| `/services-DD_Waiver-Supportive_In-Home_Services.php` | `/services/supportive-in-home/` | Long mixed-case template URL; most likely externally linked |
| `/admissions.php` | `/coordinators/` | Live today but commented out of nav; referral content moves to the coordinator page |
| `/join-our-team.php` | `/careers/` | |
| `/contact-us.php` | `/contact/` | |
| `/privacy-policy.php` | `/privacy/` | New policy text required; do not carry the generic template policy over |

## How this is implemented

- **In this demo:** the frozen build emits a redirect stub at each old
  path (meta refresh + canonical + a real link), because GitHub Pages
  cannot serve true 301s. Stubs are generated from `REDIRECTS` in
  `src/hhihc_site/data.py` and covered by tests.
- **In production:** serve real **301** redirects at the host/CDN layer
  for every row above, and verify each one live before retiring the old
  site. Examples, adapt to the chosen host:

Apache (`.htaccess`):

```apache
Redirect 301 /index.php /
Redirect 301 /about-us.php /about/
Redirect 301 /services.php /services/
Redirect 301 /services-DD_Waiver-Supportive_In-Home_Services.php /services/supportive-in-home/
Redirect 301 /admissions.php /coordinators/
Redirect 301 /join-our-team.php /careers/
Redirect 301 /contact-us.php /contact/
Redirect 301 /privacy-policy.php /privacy/
```

Netlify-style `_redirects`:

```text
/index.php / 301
/about-us.php /about/ 301
/services.php /services/ 301
/services-DD_Waiver-Supportive_In-Home_Services.php /services/supportive-in-home/ 301
/admissions.php /coordinators/ 301
/join-our-team.php /careers/ 301
/contact-us.php /contact/ 301
/privacy-policy.php /privacy/ 301
```

Do not redirect the coming-soon services anywhere: they never had their
own URLs, and inventing pages for them would imply they are live.
