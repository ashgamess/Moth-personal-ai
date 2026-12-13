# Contributing to MOTH

MOTH reuses OpenUltron as its primary codebase and incorporates selected
OpenJarvis implementations. Preserve upstream license notices and attribution
when changing or moving reused code. Keep MOTH's app identity, configuration,
credentials, and runtime data separate from both upstream projects.

## Development setup

Requirements: Python 3.11–3.13, `uv`, Node.js 22.22+, and npm 11.19+ (below 12).

```powershell
uv sync --locked --extra dev --extra desktop --extra voice --extra browser --extra ultron-desktop --extra channel-gmail --extra channel-telegram --extra inference-cloud --extra inference-google --extra tools-search
Push-Location frontend
npm ci
Pop-Location
```

Run the frontend checks with `npm test` and `npm run build` from `frontend/`.
Run the offline Python feature suites with the commands in
`.github/workflows/moth-ci.yml`. Tests must use temporary MOTH data directories
and must not contact real email, calendar, Telegram, or cloud accounts.

## Pull requests

- Describe the user-visible change and any compatibility or migration impact.
- Add or update focused tests for behavior changes.
- Run the relevant Python and frontend checks before opening a pull request.
- Keep credentials, personal data, generated build output, and local databases
  out of commits.
- Do not add release automation that publishes to PyPI or another service
  without explicit repository-owner configuration and review.
