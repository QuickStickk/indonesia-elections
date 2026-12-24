# Project scope

Status: Phase 1 (research and design). Nothing described here is implemented yet.

## Objective

Build a free, independent, open-source, historically accurate and politically neutral interactive atlas of Indonesia's electoral history, published as a static site.

## Intended audience

- Indonesian readers who want to look up results.
- Southeast Asian politics followers.
- Students, researchers and journalists.
- Anyone interested in Indonesia's political and electoral history.

The site should be usable without prior knowledge of the electoral system, and the published data should be documented well enough to be checked and reused, within the limits of each source's licence.

## Priorities

In this order:

1. Historical and factual accuracy.
2. Data integrity and reproducibility.
3. Source transparency and licensing compliance.
4. Correct electoral system implementation.
5. Usability and accessibility.
6. Performance and maintainability.
7. Visual presentation.
8. Additional features.

Accuracy is never traded for visual completeness. A missing map or a blank figure is preferable to a guessed one.

## Long-term coverage

| Election type | Indonesian term | Intended span |
|---|---|---|
| People's Representative Council | DPR (Dewan Perwakilan Rakyat) | 1955, 1971-1997, 1999-2024 |
| Constituent Assembly | Konstituante | 1955 |
| President and Vice President, direct | Pemilu Presiden | 2004-2024 |
| President and Vice President, chosen by assembly | Selection by MPR or predecessor | before 2004, held as a separate election type and never shown as a popular vote |
| Regional Representative Council | DPD (Dewan Perwakilan Daerah) | 2004-2024 |
| Provincial legislatures | DPRD Provinsi | to be established per election |
| Regency and city legislatures | DPRD Kabupaten/Kota | to be established per election |
| Regional head elections | Pilkada (governors, regents, mayors) | direct elections from 2005 |
| Related events | PSU (repeat polls), MK dispute outcomes, PAW (interim replacement), the 1999 East Timor referendum | as sources allow |

[01-electoral-history.md](01-electoral-history.md) records what has been verified for each.

## Initial release

The first end-to-end reference election is DPR 2024. The initial release covers DPR elections:

- results by electoral district (*daerah pemilihan*, "dapil");
- party votes and seats;
- candidate votes and elected members;
- district boundaries where they can be built and licensed;
- national seat distribution;
- comparisons between elections where comparison is meaningful;
- visible provenance and validation status.

The order after DPR 2024, and the reasons for any change to it, are in [08-development-roadmap.md](08-development-roadmap.md).

## Long-term features

Election type and year selectors; district maps with historical vintages; national, province and district drill-down; search; district result cards; DPR hemicycle; vote and seat breakdowns; comparisons and trends; source references and discrepancy indicators; shareable URLs; light and dark themes; mobile layout; English with Indonesian terms.

Specific to Indonesia: a parliamentary threshold view; a seat allocation explainer showing divisor steps; candidate votes within a party list; district magnitude; presidential results by province and regency/city; DPD results; a regional head explorer including contests against an empty box (*kotak kosong*); PAW history; region splits (*pemekaran*) and district lineage; an electoral reform timeline.

Later analysis: vote share against seat share, disproportionality, effective number of parties, last-seat margins, party geography and volatility, split-ticket comparisons without causal claims, candidate history, and downloadable data. Each metric must publish its method, denominator and limitations.

## Out of scope

- Live election-night results, quick counts, polling or forecasts.
- Treating Sirekap images, scraper output or preliminary tallies as certified results.
- Endorsement, commentary or ratings of parties or candidates.
- Candidate identity numbers, addresses, contact details, religion or ethnicity.
- A backend server, database server, user accounts or paid APIs.
- Digitising village-level boundaries at scale during early phases.

A coalition builder like the Malaysian atlas's is not in the initial release; see the assessment in [07-technical-architecture.md](07-technical-architecture.md).

## Success criteria

For the initial release:

- Every published figure traces to a registered source with a stated licence position.
- DPR 2024 reconciles: 84 districts and 580 seats as verified against official documents, with every unreconciled difference listed publicly.
- Recomputing seat allocation from published votes either matches the official determination or produces a documented exception.
- The site works from a GitHub Pages subpath, on desktop and mobile, by keyboard, with no visitor API keys.
- A second person can rebuild the published data from the documented sources.

## Principles

- Official results, calculated values and analysis are kept and labelled separately.
- Zero, missing, unavailable and not applicable are different things.
- Rules are tied to the elections they governed; current law is never applied backwards.
- Geography is tied to a vintage; identical names do not imply identical areas.
- Uncertainty is recorded in the [research gap register](09-research-gaps.md), not smoothed over.
- British English, with official Indonesian terms kept and glossed at first use.
