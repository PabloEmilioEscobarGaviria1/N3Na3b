# Shodan + OSINT: Authorized Research Workflow

This guide describes a passive, evidence-led workflow for reviewing internet-facing assets with Shodan and corroborating observations with public sources.

## 1. Authorization and scope

Before searching, document:

- Asset owner and point of contact
- Written authorization and permitted purpose
- Exact approved domains, IP addresses, or CIDR ranges
- Assessment dates and any exclusions
- Data-retention and redaction requirements

Do not use a query to investigate unrelated organizations, private individuals, or assets outside the approved scope.

## 2. Configure the Shodan CLI

Install the official Shodan CLI using the installation instructions maintained by Shodan. Keep the API key private. Set it through an environment variable or the CLI's supported configuration; never commit keys to Git.

Example environment variable (Linux/macOS shell):

```bash
export SHODAN_API_KEY="YOUR_SHODAN_API_KEY"
```

For PowerShell:

```powershell
$env:SHODAN_API_KEY = "YOUR_SHODAN_API_KEY"
```

Do not paste a real API key into screenshots, issues, logs, or repository files.

## 3. Use narrowly scoped search queries

Replace placeholders only with domains or network ranges covered by your authorization.

```text
hostname:example.com
net:203.0.113.0/24
hostname:assets.example.com
```

The IP range above is documentation-only (TEST-NET-3), not a real target. Shodan query syntax and available filters can change; consult the official Shodan help before use.

Example CLI searches:

```bash
shodan search 'hostname:example.com'
shodan search 'net:YOUR_AUTHORIZED_CIDR'
```

Use only approved scope values. Do not run broad searches for exposed cameras, industrial control systems, databases, remote desktops, or other third-party services.

## 4. Record observations, not assumptions

For each relevant result, capture only the minimum metadata needed:

| Field | Description |
|---|---|
| Observation ID | Unique local identifier |
| Asset | Authorized hostname or IP |
| Port / transport | As reported by Shodan |
| Service / product | Banner metadata, if present |
| First/last observed | Timestamp supplied by the source |
| Source | Shodan result URL or record reference |
| Validation | Unconfirmed / owner-confirmed / resolved |
| Notes | Redacted, non-sensitive context |

Do not attempt to authenticate, retrieve data, exploit a service, or probe beyond the approved assessment plan.

## 5. Corroborate with independent public sources

Use sources appropriate to the authorized asset:

- Official asset inventory and owner confirmation
- Public DNS records
- Certificate Transparency logs
- Official vendor documentation and security advisories
- Shodan observation timestamps and historical context

A banner can be stale, misleading, proxied, or associated with shared infrastructure. Do not infer ownership or vulnerability from a banner alone.

## 6. Write a defensible report

```text
Finding:
Asset and authorization reference:
Observation date:
Source and query:
Observed metadata:
Independent corroboration:
Owner validation:
Confidence: Low / Medium / High
Limitations:
Recommended owner action:
```

Use confidence labels consistently. High confidence requires reliable, current evidence and independent corroboration; it does not mean that exploitation was attempted.

## 7. Data handling

- Never store API keys or credentials in this repository.
- Redact personal data, internal hostnames, and sensitive network details before publication.
- Do not publish information that could facilitate unauthorized access.
- Follow Shodan's terms, the asset owner's policies, and applicable law.
- Delete collected data when the approved retention period ends.

## Official references

- Shodan: https://www.shodan.io/
- Shodan CLI documentation: https://cli.shodan.io/
- Shodan search query reference: https://www.shodan.io/search/filters
- Certificate Transparency overview: https://certificate.transparency.dev/
