# Moved

Task 2 was retargeted to **Stripe Test Mode**. Use this repository instead:

**https://github.com/aloc999/stripe-testmode-api-automation**

---

# VAT Comply API Automation — Pytest + Requests (superseded)

Original Task 2 of the 24Slides QA Automation assessment.

Python API test suite for [VAT Comply](https://www.vatcomply.com/documentation): EU VAT number checks, ECB exchange rates, currency metadata, and geolocation. Invalid-credential handling is proven against [Trello](https://developer.atlassian.com/cloud/trello/rest/) (also an allowed Task 2 target) because VAT Comply is a public API and does not issue keys.

## Why this target

VAT Checker is one of the listed Task 2 systems. It has real business payloads (registered company vs. well-formed-but-unknown VAT), structured 4xx errors, and a stable JSON contract — enough to show positive, negative, schema, and performance testing without committing secrets.

## Architecture

```
src/
  config.py            ← .env / environment manager (secrets never logged)
  clients/vat_client.py
  schemas/vat.py       ← jsonschema contracts
  utils/assertions.py  ← status, JSON, schema, timing
tests/
  test_vat_positive.py
  test_vat_negative.py
  test_schema.py
  test_performance.py
  test_auth.py
```

## Prerequisites

- Python 3.11+
- pip

## Setup

```bash
git clone https://github.com/aloc999/vatcomply-api-automation-pytest.git
cd vatcomply-api-automation-pytest
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Required packages:

| Package | Role |
| --- | --- |
| `requests` | HTTP client |
| `pytest` | Runner |
| `python-dotenv` | `.env` loading |
| `jsonschema` | Payload contracts |
| `pytest-html` | Self-contained HTML report |
| `pytest-xdist` | Parallel workers (`-n auto`) |
| `pytest-timeout` | Hung-call guard |

**Never commit `.env`.** `VAT_API_KEY` is optional and omitted from git.

## How to run

```bash
pytest                          # full suite, parallel, HTML report
pytest -m smoke                 # smallest useful pack
pytest -m "positive or schema"  # selected layers
pytest -n 1 tests/test_auth.py  # single file, sequential
```

Headless is the only mode for API tests. There is no browser.

## Report

After a run, open:

```
reports/report.html
```

Each case logs HTTP status and, for performance tests, elapsed milliseconds.

## Coverage

| Layer | What is asserted |
| --- | --- |
| Positive | Google Ireland VAT is valid; DE dummy VAT is well-formed but invalid; EUR/USD rates; currency catalog; geolocation |
| Negative | Missing `vat_number` (422), empty/malformed VAT (400), unsupported currency (400), unknown route (404) |
| Schema | VAT, rates, currencies, geolocate, and error envelopes via `jsonschema` |
| Performance | Core GETs complete under `VAT_MAX_RESPONSE_MS` (default 1000ms) |
| Auth | Config redaction; Trello rejects an invalid key (401) and a missing key |

## Design notes for reviewers

- **Config manager, not scattered `os.getenv`.** `Settings.redacted()` is what logs and reports are allowed to print.
- **One client, many assertions.** Tests do not build URLs; they call `VatClient`.
- **Public API + real 401.** Auth failure is demonstrated on Trello so the suite does not fake a key check against an open endpoint.
- **User-Agent is set.** Cloudflare in front of VAT Comply rejects default Python urllib/requests banners.

## License

MIT
