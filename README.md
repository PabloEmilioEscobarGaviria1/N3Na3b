# N3Na3b

**A Shodan-assisted OSINT and claim-verification workspace.**

N3Na3b helps researchers investigate public claims, organize open-source evidence, and review the internet-facing exposure of assets they own or are explicitly authorized to assess.

## Project scope

- Public-source OSINT and evidence-based claim verification.
- Passive review of Shodan-indexed exposure for authorized assets.
- Source provenance, timestamps, corroboration, and confidence tracking.
- Reproducible reports that separate facts, assumptions, disputed claims, and unknowns.

> **Authorization boundary:** Use this project only with public information and systems you own or have written permission to assess. Shodan search results are observations, not permission to access a system. This project does not support exploitation, credential attacks, access-control bypass, doxxing, or acquisition of stolen/private data.

## Shodan + OSINT workflow

1. **Define scope.** Record the organization or asset owner, written authorization, approved domains/IP ranges, and assessment window.
2. **Search Shodan.** Use narrowly scoped queries for the authorized domain or network. Do not broaden searches to unrelated organizations or devices.
3. **Review metadata.** Record the IP, port, observed service/banner, timestamp, and Shodan result URL. Avoid collecting payloads or attempting to log in.
4. **Corroborate.** Compare observations with the owner's asset inventory, DNS records, certificate transparency data, and official documentation.
5. **Validate carefully.** Confirm findings with the asset owner or through approved, non-invasive checks. A stale banner or indexed result is not proof of current exposure.
6. **Report.** Describe evidence, uncertainty, potential impact, remediation suggestions, and the limits of the data.

See [the Shodan and OSINT workflow](docs/SHODAN_OSINT_WORKFLOW.md) for safe query examples and a report template.

## Claim-verification workflow

1. **Define a claim** as a specific, testable statement.
2. **Collect evidence** from public, authorized, and preferably primary sources.
3. **Evaluate sources** for provenance, authority, recency, independence, context, and incentives.
4. **Cross-check** with independent sources and actively seek contradictions.
5. **Assess** as *Supported*, *Partially supported*, *Unverified*, *Disputed*, or *False*.
6. **Publish** citations, confidence, limitations, and a concise explanation.

## Planned modules

| Module | Purpose | Status |
|---|---|---|
| Claim Registry | Store claims, topics, and review status | Planned |
| Source Manager | Track URLs, dates, authors, and source types | Planned |
| Evidence Ledger | Link evidence to claims and conclusions | Planned |
| Shodan Exposure Review | Organize authorized, passive exposure observations | Planned |
| Credibility Assessment | Apply a transparent source-evaluation checklist | Planned |
| Reports | Export cited findings and confidence assessments | Planned |

## Source-evaluation checklist

- **Provenance:** Can the original publisher and source be identified?
- **Authority:** Does the author or organization have relevant expertise?
- **Recency:** Is the information current enough for the claim?
- **Corroboration:** Do independent sources support it?
- **Context:** Is the material complete and represented accurately?
- **Incentives:** Could the source have a financial, political, or personal motive?
- **Limitations:** What does this source not establish?

A high number of reposts does not count as independent confirmation.

## Responsible use

- Use only public information or information you are explicitly authorized to access.
- Assess only assets you own or are authorized to assess.
- Respect privacy, terms of service, copyright, and applicable laws.
- Do not target, harass, doxx, or attempt to identify private individuals.
- Do not access, buy, download, or redistribute stolen credentials or private datasets.
- Do not exploit services, bypass authentication, or evade access controls.
- Minimize personal data in notes and reports; redact sensitive details.
- Treat automated results as leads, not proof.

## Suggested report format

```text
Assessment title:
Scope and authorization:
Date reviewed:
Claim or asset:
Assessment:
Confidence:

Summary:
Supporting evidence:
Contradicting evidence:
Observed services (authorized assets only):
Sources and timestamps:
Limitations:
Recommended remediation or next steps:
```

## Roadmap

- [ ] Define a versioned claim and evidence data model
- [ ] Build a simple claim registry
- [ ] Add source capture and citation validation
- [ ] Add an authorized-asset Shodan observation importer
- [ ] Add an evidence timeline
- [ ] Implement transparent confidence scoring
- [ ] Create an exportable research report
- [ ] Add tests and documentation

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting changes. Security concerns should be reported privately; see [SECURITY.md](SECURITY.md).

## Disclaimer

N3Na3b is a research and documentation project, not an authoritative fact-checking body or a penetration-testing service. Shodan data may be delayed, incomplete, or inaccurate. Users are responsible for confirming authorization and complying with applicable laws and platform terms.

## License

This project is licensed under the GNU Affero General Public License v3.0 (AGPL-3.0). See [LICENSE](LICENSE).
