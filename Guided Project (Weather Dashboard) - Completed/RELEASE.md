# Release checklist

Tick every box before tagging a release. The checklist below covers the release-readiness gates we have established. The deploy and rollback sections describe what the next team does once a platform has been chosen; they are documented now so the procedure is ready when the deploy moment arrives.

## Pre-release checks (do these in DT402)

- [ ] `pytest -m "not e2e"` passes locally.
- [ ] The GitHub Actions workflow is green on the latest commit.
- [ ] `ruff check .` is clean.
- [ ] `pip-audit` reports no high-severity advisories.
- [ ] `.env` is in `.gitignore`; only `.env.example` is committed.
- [ ] `requirements.txt` and `requirements-dev.txt` have pinned versions.
- [ ] `sbom.json` regenerated for this release (`python -m cyclonedx_py requirements requirements.txt -o sbom.json`).
- [ ] `gunicorn --bind 0.0.0.0:8000 app:app` serves the dashboard locally.
- [ ] The release is tagged with `git tag -a vYYYY.MM.DD -m "Release notes"` and pushed.

## Deploy (for the team that picks this up)

Once you are ready to deploy the dashboard and have picked a deployment platform, follow the platform's instructions to connect the repository and set the environment variables. Then:

1. Merge the release PR into `main`.
2. Watch the GitHub Actions run; abort if any step fails.
3. The platform pulls the new commit, builds the image (using the
   `Procfile` or the `Dockerfile`) and starts the container.
4. Hit the public URL. Confirm `/` returns 200 and all four charts render.

## Rollback (for the team that picks this up)

If a release is broken, prefer rollback over emergency patching.

1. On the chosen platform's dashboard, open the service's deploys/releases tab.
2. Find the previous successful deploy.
3. Trigger a rollback to that deploy. The previous container goes live within 30 to 60 seconds on every platform listed above.
4. File a follow-up issue describing what broke and how it will be fixed before the next release.
