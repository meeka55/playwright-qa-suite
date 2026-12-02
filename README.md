# playwright-qa-suite

![tests](https://github.com/meeka55/playwright-qa-suite/actions/workflows/tests.yml/badge.svg)

A Python and Playwright test suite covering UI, public API and ML-service integration checks. It is a practice project using public demo sites (SauceDemo and JSONPlaceholder) and a separate voice-spoof-detector project. It is not production work.

## What it covers

- **UI tests:** login, locked-out user, wrong password, cart badge and checkout, written with page objects.
- **Public API tests:** response fields, 404 handling and create returns 201.
- **ML API integration tests:** health and model readiness, valid WAV upload, invalid audio handling and minimum-duration validation against a locally started FastAPI service.
- **Reusable components:** page objects in `pages/`, fixtures in `conftest.py`, data builders in `utils/`.
- **Evidence on failure:** screenshots, traces and video are saved automatically; an HTML report is generated.
- **Integration measurements:** local API response times and status codes are written to `test-results/voice-api-validation.json`.
- **Traceability:** tests carry `@pytest.mark.req("REQ-xxx")` markers; see `docs/traceability.md`.
- **CI:** GitHub Actions runs the suite on pushes and pull requests and uploads the report and test evidence.

## Setup

The voice API integration tests require the sibling `voice-spoof-detector` repository.

From the directory containing this repository, clone the detector if it is not already present:

```bash
git clone https://github.com/meeka55/voice-spoof-detector.git ../voice-spoof-detector
```

Install the QA and detector projects:

```bash
python -m pip install -r requirements.txt
python -m pip install -e ../voice-spoof-detector
python -m playwright install --with-deps chromium
```

## Run tests

Run the complete suite:

```bash
python -m pytest
```

Run only UI and public API tests:

```bash
python -m pytest tests/ui tests/api
```

Run only voice detector API integration tests:

```bash
python -m pytest tests/voice_api -m voice_api -v
```

## Voice API test scope

The integration fixture creates a small temporary model using synthetic test data, starts the detector API locally, sends HTTP requests with generated WAV audio, and shuts the service down after the test session.

These tests validate API availability, response structure and input validation. They do not evaluate research-model accuracy or establish production performance. The response times in the JSON report are local test measurements, not a production benchmark. The synthetic test audio is not a substitute for the ASVspoof evaluation dataset.

## Failure triage

`docs/failure-triage.md` records three deliberate failures, with the real output in `docs/triage_evidence/`, sorted into test code, test data and environment causes. The last two commits show replacing a brittle fixed wait with `expect`'s automatic retry.

## How I used AI

I used an AI assistant to help draft the initial structure and test code. I ran the suite, adjusted selectors against the demo site, and wrote the triage notes from failures I observed myself.

## Limits

Small suite, Chromium coverage, public demo targets and synthetic audio for integration checks. No visual regression testing or production performance benchmarking.

## Test Results

Latest local full-suite run:

| Test category | Tests |
|---|---:|
| UI and public API tests | 8 |
| Voice detector API integration tests | 4 |
| **Total** | **12 passed** |

**Latest full-suite result:** `12 passed in 11.54s`

### Voice API integration checks

The voice detector integration tests independently passed:

- Health endpoint and model readiness
- Valid WAV audio upload and detection response
- Invalid audio rejection (`422`)
- Audio below minimum duration rejection (`422`)

The integration tests train a temporary model using synthetic data and start a local FastAPI service. The response-time measurements are local test observations, not production performance benchmarks.

> These results validate API integration and input handling. They do not measure the detector's research accuracy or establish production readiness.

GitHub Actions runs the full suite on pushes and pull requests. See the workflow badge above for the latest CI status.

## Visual Test Evidence

### Test distribution

The suite contains 12 passing tests across UI, public API and voice detector API integration.

![Automated test results chart](docs/images/test-results-chart.png)

### Pytest HTML report

The following screenshot shows the generated pytest HTML execution report.

![Pytest HTML report](docs/images/pytest-report.png)

## Requirement Traceability

Each automated test is linked to a documented requirement using custom pytest markers (`@pytest.mark.req`). This provides a clear mapping between expected behavior and its corresponding automated test.

The project currently maps all 12 automated tests to requirement IDs REQ-001 through REQ-012.

See the [Requirement Traceability Matrix](docs/traceability.md) for the complete mapping.
