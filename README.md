# N3Na3b

**Shodan-assisted OSINT and claim-verification workspace.**

N3Na3b is a cross-platform research application for public-source intelligence, authorized internet-exposure review, and evidence-led claim verification.

## Application features

- **Shodan Explorer:** passive search of Shodan-indexed metadata, restricted by a server-side allow-list of authorized hostnames, IP addresses, and CIDR ranges.
- **Claim Verification:** structures claims and source references into a human review checklist. It does not invent automated truth verdicts.
- **Source Ledger:** registers HTTPS source references and provenance notes for manual review.
- **Reports:** reusable assessment template for findings, evidence, contradictions, confidence, and limitations.
- **Responsive web app:** works in modern desktop and mobile browsers. Can be installed as a PWA where supported.

## Run with Docker

1. Copy .env.example to .env.
2. Set SHODAN_API_KEY and AUTHORIZED_SCOPES. Include only assets you own or have written permission to assess.
3. Start the application:

```bash
docker compose up --build -d
```

4. Open http://localhost:8000. Interactive API documentation is at http://localhost:8000/docs.

## Run locally

Requires Python 3.12+.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# Linux:
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --host 127.0.0.1 --port 8000 --reload
```

Set SHODAN_API_KEY and AUTHORIZED_SCOPES in the process environment before using Shodan. The .env.example file is a template; the app does not automatically load .env outside Docker Compose.

## Configuration

- SHODAN_API_KEY: Shodan API key, kept on the server only.
- AUTHORIZED_SCOPES: comma-separated exact hostnames, IP addresses, or CIDR networks. Search requests outside this allow-list are rejected.
- CORS_ORIGINS: allowed browser origins for deployments that serve the API separately. Keep this restrictive in production.

Never commit API keys, tokens, private asset inventories, or sensitive research results.

## Architecture

- Frontend: HTML, CSS, vanilla JavaScript, responsive PWA shell.
- Backend: Python, FastAPI, Pydantic, Requests.
- Deployment: Docker and Docker Compose.
- API: GET /api/health, POST /api/shodan/search, POST /api/claims/analyze, POST /api/sources/inspect.

The Shodan integration uses indexed search results only. It does not scan, exploit, authenticate to, or interact with discovered services. Shodan results may be stale and are not proof of vulnerability or ownership.

## Security and responsible use

Use only public information and systems you own or are explicitly authorized to assess. Do not target private individuals, doxx, bypass authentication, exploit services, or access stolen/private datasets. Treat automated results as leads, manually verify source provenance, redact sensitive details, and follow applicable laws and Shodan terms.

See [docs/SHODAN_OSINT_WORKFLOW.md](docs/SHODAN_OSINT_WORKFLOW.md) for the research workflow. See [SECURITY.md](SECURITY.md) for vulnerability reporting.

## Status

This is an initial functional foundation. Claim and source records are not persisted yet; the UI is not a multi-user case-management system. Add a database, authentication, audit logging, rate limiting, and HTTPS reverse proxy before exposing an instance to the public internet.

## License

GNU Affero General Public License v3.0 (AGPL-3.0). See [LICENSE](LICENSE).
