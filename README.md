# playwright-qa-suite

![tests](https://github.com/meeka55/playwright-qa-suite/actions/workflows/tests.yml/badge.svg)

A Python and Playwright test suite covering UI and API checks, built as a practice project against public demo sites (SauceDemo and JSONPlaceholder). It is not production work.

## What it covers
- **UI tests:** login, locked-out user, wrong password, cart badge, checkout, written with page objects.
- **API tests:** response fields, 404 handling, create returns 201.
- **Reusable components:** page objects in `pages/`, fixtures in `conftest.py`, data builders in `utils/`.
- **Evidence on failure:** screenshots, traces and video are saved automatically, and an HTML report is generated.
- **Traceability:** each test carries a `@pytest.mark.req("REQ-xxx")` marker; see `docs/traceability.md`.
- **CI:** GitHub Actions runs the suite on every push and uploads the report and traces.

## Run it
    pip install -r requirements.txt
    playwright install --with-deps chromium
    pytest

## Failure triage
`docs/failure-triage.md` records three deliberate failures, with the real output in `docs/triage_evidence/`, sorted into test code, test data and environment causes. The last two commits show replacing a brittle fixed wait with `expect`'s automatic retry.

## How I used AI
I used an AI assistant to help draft the initial structure and test code. I ran the suite, adjusted selectors against the demo site, and wrote the triage notes from failures I observed myself.

## Limits
Small suite, one browser (Chromium), public demo targets, and no performance or visual testing.
