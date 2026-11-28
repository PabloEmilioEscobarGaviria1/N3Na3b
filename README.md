# N3Na3b

**An open-source intelligence (OSINT) and claim-verification workspace.**

N3Na3b is a research project for checking whether online claims are supported by reliable evidence. It helps researchers collect public information, compare sources, assess credibility, and publish transparent findings.

> **Scope:** Lawful, ethical research using public and authorized sources only. This project does not provide access to stolen data, private accounts, credential dumps, or illicit marketplaces.

## Goals

- Verify claims against multiple independent sources.
- Preserve source links, publication dates, and evidence notes.
- Distinguish confirmed facts, disputed claims, assumptions, and unknowns.
- Record confidence levels and explain how conclusions were reached.
- Support responsible OSINT workflows using public information.
- Make findings reproducible and easy to review.

## Core workflow

1. **Define a claim** — write a specific, testable statement.
2. **Collect evidence** — use public websites, official records, research papers, and other authorized sources.
3. **Evaluate sources** — check provenance, date, expertise, independence, and possible bias.
4. **Cross-check** — seek independent corroboration and actively look for contradictions.
5. **Assess** — label the result as *Supported*, *Partially supported*, *Unverified*, *Disputed*, or *False*.
6. **Publish** — provide citations, limitations, and a concise explanation.

## Planned modules

| Module | Purpose | Status |
|---|---|---|
| Claim Registry | Store claims, topics, and review status | Planned |
| Source Manager | Track URLs, dates, authors, and source types | Planned |
| Evidence Ledger | Link evidence to claims and conclusions | Planned |
| Credibility Assessment | Apply a transparent source-evaluation checklist | Planned |
| OSINT Workspace | Organize research from public and authorized sources | Planned |
| Reports | Export cited findings and confidence assessments | Planned |

## Source-evaluation checklist

For every source, record:

- **Provenance:** Who published it, and can the original be located?
- **Authority:** Does the author or organization have relevant expertise?
- **Recency:** Is the information current enough for the claim?
- **Corroboration:** Do independent sources support it?
- **Context:** Is the material complete and represented accurately?
- **Incentives:** Could the source have a financial, political, or personal motive?
- **Limitations:** What does this source not establish?

A high number of reposts does not count as independent confirmation.

## Responsible use

- Use only information that is public or that you are explicitly authorized to access.
- Respect privacy, terms of service, copyright, and applicable laws.
- Do not target, harass, dox, or attempt to identify private individuals.
- Do not access, buy, download, or redistribute stolen credentials or private datasets.
- Do not bypass authentication, access controls, or technical restrictions.
- Minimize personal data in notes and reports; redact sensitive details.
- Treat automated results as leads, not proof.

### Shodan and internet-exposure research

Shodan may be used only for lawful, non-invasive research into publicly indexed internet-facing assets. Focus on assets you own or are authorized to assess. Do not attempt exploitation, authentication bypass, disruption, or access to exposed data. Follow Shodan's terms and the relevant service owner's policies.

## Suggested report format

```text
Claim:
Assessment:
Confidence:
Date reviewed:

Summary:
Supporting evidence:
Contradicting evidence:
Sources:
Limitations:
Next steps:
```

## Roadmap

- [ ] Define a versioned claim and evidence data model
- [ ] Build a simple claim registry
- [ ] Add source capture and citation validation
- [ ] Add an evidence timeline
- [ ] Implement transparent confidence scoring
- [ ] Create an exportable research report
- [ ] Add tests and documentation

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting changes. Security concerns should be reported privately; see [SECURITY.md](SECURITY.md).

## Disclaimer

N3Na3b is a research and documentation project, not an authoritative fact-checking body. Assessments may be incomplete or change when new evidence appears. Users are responsible for ensuring that their research complies with applicable laws and platform rules.

## License

This project is licensed under the GNU Affero General Public License v3.0 (AGPL-3.0). See [LICENSE](LICENSE).
