# Development roadmap

No phase starts without the owner's go-ahead. No dates are promised.

## Recommended first release

**Build first**

- DPR 2024: national seat and vote summary, threshold view, 84 district pages, party seats, candidate votes and elected members.
- A district grid as the primary view, with a searchable table.
- A derived district map, if the boundary checks pass.
- Source, version and discrepancy notes on every page.
- Seat allocation explainer for a district.

**Defer**

- Coalition builder.
- Regional heads and DPRD Kabupaten/Kota.
- Pre-1999 elections.
- Village-level geography.
- Derived analytics beyond vote share and seat share.

## Order of coverage

The requested order is kept with one change: **presidential and DPD 2024 move directly after DPR 2019**, before DPR 2014-1999.

| Order | Content | Reason |
|---|---|---|
| 1 | DPR 2024 | Best-documented reference case |
| 2 | DPR 2019 | Same method; tests comparison and region change |
| 3 | President 2024 and DPD 2024 | Same source series and poll; cheap, and tests the election-type design early |
| 4 | DPR 2014, 2009, 2004, 1999 | Older methods and weaker sources |
| 5 | Presidential 2004-2019, DPD 2004-2019 | |
| 6 | 1955 and New Order | Needs archival work and careful framing |
| 7 | Regional heads | Many contests, changing rules |
| 8 | DPRD Provinsi, then Kabupaten/Kota | Largest volume |

## Phases

### Phase 1: research and design (this phase)

- **Objective**: establish scope, sources, rules and architecture.
- **Dependencies**: none.
- **Deliverables**: the documents in `docs/`, `README.md`, `DATA_LICENSE.md`, agent guidance.
- **Proposed files**: as committed.
- **Tests**: link, identifier and arithmetic checks on the documents.
- **Acceptance**: claims carry sources or are marked unverified; gaps are listed.
- **Risks**: secondary sources; transcribed law texts.
- **Exit**: owner review.

### Phase 2: DPR 2024 data

Status: started 24 December 2026. Party, candidate and seat data reconcile for the amended results. Voter and ballot statistics, the region register and machine-readable exports remain. Results are published by owner decision (G040).

- **Objective**: a reproducible, validated DPR 2024 dataset.
- **Dependencies**: owner decision on publishing figures from KPU documents (G040).
- **Deliverables**: acquisition script with hash lock; party, candidate and party-only tables for the current determination; party and region registers; validation report.
- **Proposed files**: `scripts/sources/kpu_2024.py`, `scripts/rules/sainte_lague.py`, `scripts/validate.py`, `scripts/build_data.py`, `data/mappings/`, `data/build/dpr/2024/`, `test/`.
- **Tests**: rule unit tests; table-sum checks; allocation against the official determination; privacy scan; deterministic rebuild.
- **Acceptance**: 84 districts, 580 seats; party-only plus candidates equals party totals or each difference is listed; amended figures reconciled or clearly excluded; fresh build equals committed output.
- **Risks**: scanned pages; amendments changing district figures; name normalisation.
- **Exit**: owner accepts the validation report.

### Phase 3: DPR 2024 boundaries

- **Objective**: derived district geometry with stated class and licence.
- **Dependencies**: district composition table checked name by name; choice of boundary source and geometry tool.
- **Deliverables**: region register with BPS and Kemendagri codes; composition mapping; simplified TopoJSON; coverage report.
- **Proposed files**: `scripts/build_boundaries.py`, `data/boundaries/catalogue.json`, `data/boundaries/source-lock.json`, `data/mappings/dapil-2024.csv`.
- **Tests**: every region covered exactly once; no district lost in simplification; size limits.
- **Acceptance**: all 84 districts shown or listed as missing; attribution visible; derivation class displayed.
- **Risks**: feature counts that do not match the 514 regions; licence of better sources; file size.
- **Exit**: geometry reviewed by eye and by check.

Status of the map: DPR 2024 built on 24 December 2026 as a derived (class C) map. Official or current BIG geometry is still not used.

### Phase 4: DPR 2024 site

Status: built for local use on 24 December 2026, ahead of Phase 3 at the owner's request: district list instead of a map. Continuous integration and GitHub Pages deployment added the same day. Not done: a keyboard and screen-reader review by a person.

- **Objective**: a usable, accessible public site for one election.
- **Dependencies**: Phases 2 and 3 (the grid view needs only Phase 2).
- **Deliverables**: national and district views, seat chart, search, explainer, source notes, themes.
- **Proposed files**: `index.html`, `css/`, `js/core/`, `js/id/`, `scripts/assemble_site.py`, `.github/workflows/`.
- **Tests**: `node --test`; Playwright smoke test under `/indonesia-elections/`; keyboard and contrast checks.
- **Acceptance**: works on phone and desktop, by keyboard, with map failure falling back to the grid; initial load within budget.
- **Risks**: 580 seats and 18 parties on small screens; party colour contrast.
- **Exit**: owner approves deployment.

### Phase 5: DPR 2019, President 2024, DPD 2024

Status of Phases 5 to 9, 24 December 2026: the owner asked for all phases. Built from a secondary source (S171): national DPR and Konstituante results 1955 to 2019, direct presidential results 2004 to 2024 by province, the 1999 assembly selection, 2019 provincial council seat counts and 2024 regional heads. Not built: DPD, other regional council and regional head data, and official district or candidate detail (G055, G057). The acceptance criteria below are therefore not met.

- **Objective**: comparison and a second and third election type.
- **Dependencies**: 2019 determination and district annex; region lineage for Papua.
- **Deliverables**: datasets, views, comparison with explicit limits.
- **Proposed files**: `data/build/dpr/2019/`, `data/build/president/2024/`, `data/build/dpd/2024/`.
- **Tests**: as above; comparison only where district composition is identical.
- **Acceptance**: presidential distribution test shown; no false district swings.
- **Risks**: 2019 sources; different province counts.
- **Exit**: owner review.

### Phase 6: DPR 1999-2014 and earlier presidential and DPD

- **Objective**: the reform-era series.
- **Dependencies**: official results and district annexes for each year; verified allocation methods.
- **Deliverables**: datasets with per-election rule records; trend views.
- **Proposed files**: further `scripts/sources/` and `scripts/rules/`.
- **Tests**: each rule against hand-worked cases and official seats.
- **Acceptance**: every unreproduced allocation documented.
- **Risks**: missing district results; court-altered seats.
- **Exit**: owner review per election.

### Phase 7: 1955 and New Order

- **Objective**: historical series with context.
- **Dependencies**: archival and scholarly sources (G030, G031).
- **Deliverables**: datasets, contextual notes, appointed-seat handling.
- **Proposed files**: `data/source/historical/`.
- **Tests**: totals against printed tables.
- **Acceptance**: restricted competition stated on every relevant view; no district map without evidence.
- **Risks**: no machine-readable sources; contested figures.
- **Exit**: owner review of wording.

### Phase 8: regional heads

- **Objective**: a Pilkada explorer, starting with 2024.
- **Dependencies**: per-region official results; rules history; special regions.
- **Deliverables**: contests, pairs, empty-box contests, repeat polls.
- **Proposed files**: `data/build/regional/`.
- **Tests**: winner rule in force; region existence on poll date.
- **Acceptance**: every contest has a stated source or is listed as missing.
- **Risks**: volume; scattered publication.
- **Exit**: owner review.

### Phase 9: DPRD

- **Objective**: provincial, then regency and city legislatures.
- **Dependencies**: district definitions per council; storage plan.
- **Deliverables**: per-province lazy-loaded data.
- **Proposed files**: `data/build/dprd/`.
- **Tests**: seat totals per council; size limits.
- **Acceptance**: coverage reported per council.
- **Risks**: very large candidate volume; repository size.
- **Exit**: owner review.
