# Workflows

One workflow, `.github/workflows/pages.yml`, split into separate
validate / build / deploy jobs. Upload and deploy never share a job:
a single-job Pages workflow intermittently fails with "found 0
artifacts", and re-running it produces "multiple artifacts named
github-pages". With the split, a failed deploy job can simply be
re-run on its own.

| Job | Runs when | What it does |
|---|---|---|
| `validate` | push to `main`, pull requests, manual | Python 3.11 + 3.12 matrix: install, `ruff check .`, `pytest` |
| `build` | after `validate` passes | Freeze the Flask app to static HTML in `site/`, upload the Pages artifact |
| `deploy` | after `build`, `main` only | Deploy the uploaded artifact to GitHub Pages |

Dependabot (`.github/dependabot.yml`) checks pip and GitHub Actions
monthly, grouped into one pull request per ecosystem.

## Actions used

| Action | Vendor | Where to find it | Typical usage |
|---|---|---|---|
| `actions/checkout@v7` | GitHub | https://github.com/actions/checkout | Check out the repository so later steps can build/test it |
| `actions/setup-python@v7` | GitHub | https://github.com/actions/setup-python | Install a pinned Python version, with pip caching |
| `actions/configure-pages@v6` | GitHub | https://github.com/actions/configure-pages | Configure GitHub Pages for the build (base path, environment) |
| `actions/upload-pages-artifact@v5` | GitHub | https://github.com/actions/upload-pages-artifact | Package the frozen `site/` directory as the Pages artifact |
| `actions/deploy-pages@v5` | GitHub | https://github.com/actions/deploy-pages | Publish the uploaded artifact to GitHub Pages |

All actions are first-party GitHub actions; there are no third-party
actions in this workflow. Versions were matched to the maintainer's
other live Pages projects (jpl-dev) at setup time; Dependabot keeps
them current.
