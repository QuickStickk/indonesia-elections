# Proposed data schema

Status: proposal. No pipeline or data files exist. All examples below are **synthetic**: names, identifiers and numbers are invented and must not be quoted as results.

## Design rules

1. Election types keep their own result shapes. A presidential ticket, a DPR party list and a DPD candidate are not forced into one record.
2. Votes and seats are integers. `null` means not known; it is never written as `0`.
3. Source values, calculated values and corrected values are separate fields or layers.
4. Every record that carries figures points to a source document and its version.
5. Internal identifiers are stable and ours. Official codes are stored beside them, never used as primary keys.
6. Names are stored as published, in a single `name` field. Indonesian names may be one word; no given-name/surname split.

## Value states

A bare `null` cannot say why a value is absent. Where the difference matters, a sibling `status` map records it.

| State | Stored as | Meaning |
|---|---|---|
| Zero | `0` | The source reports zero |
| Unknown | `null` | Expected to exist, not yet obtained (default for `null`) |
| Unavailable | `null` + `"unavailable"` | Searched; the source does not publish it or it is lost |
| Not applicable | `null` + `"notApplicable"` | The concept does not exist for this election (for example candidate votes under a closed list) |
| Illegible | `null` + `"illegible"` | Present in a scan but not readable with confidence |

```json
{ "candidateVotes": null, "status": { "candidateVotes": "notApplicable" } }
```

## Identifiers

| Object | Pattern | Example | Notes |
|---|---|---|---|
| Election | `<type>-<year>[-<qualifier>]` | `dpr-2024`, `pres-2004-r2` | |
| District | `<election>:<slug>` | `dpr-2024:contoh-i` | Scoped to the election. A district with the same name in another election is a different record |
| Region | `reg-<our number>` | `reg-000123` | Carries `bps`, `kemendagri` codes with validity dates, mapped explicitly |
| Party | `party-<slug>` | `party-contoh` | Electoral numbers belong to the participation record, not the party |
| Person | `person-<our number>` | `person-000001` | Only linked across elections after manual review |
| Candidacy | `<contest>:<party>:<list position>` | | The default unit; does not require a `person` link |
| Source | `Snnn` plus document version | `S101@sha256:…` | |

## Entities and relationships

```
Election ─┬─ ElectionRules (threshold, allocation method, list type, effective range)
          ├─ PartyParticipation ── Party ── PartyRelation (rename, merger, split, successor)
          ├─ District ── DistrictMembership ── Region ── RegionLineage
          │     └─ BoundaryFeature (vintage)
          └─ Contest (per district or office) ── Round
                 ├─ ContestStatistics
                 ├─ PartyResult ── CandidateResult        (legislative)
                 ├─ CandidateResult                       (DPD)
                 ├─ TicketResult / empty-box result       (president, regional head)
                 ├─ SeatAllocation (computed check)
                 └─ Determination ── Membership ── Replacement (PAW)
SourceDocument ── Provenance ── (any figure)
Correction ── (targets a record and field)
QualityFlag ── (targets any record)
```

## Core entities

Types: `str`, `int`, `bool`, `date` (ISO 8601), `enum`, `ref` (identifier). A trailing `?` allows `null`.

| Entity | Fields |
|---|---|
| Election | `id` ref; `type` enum `dpr, konstituante, pres, pres-indirect, dpd, dprd-prov, dprd-kab, gov, regent, mayor, referendum`; `institution` str; `officialName` str; `pollDate` date?; `constitutionalPeriod` enum; `competitiveness` enum `competitive, restricted` with `contextSources`; `term` {`start`, `end`}? |
| ElectionRules | `election` ref; `listType` enum `closed, semi-open, open, sntv, two-round, plurality, assembly`; `allocationMethod` str (versioned, e.g. `sainte-lague-2019`); `threshold` {`percent`, `base`, `appliesTo[]`}?; `legalBasis[]` {`instrument`, `article`, `source`} |
| Party | `id`; `names[]` {`name`, `short`, `from`, `to`}; `scope` enum `national, aceh-local` |
| PartyParticipation | `election`, `party`; `electoralNumber` int?; `nameOnBallot` str; `coalition` ref? |
| PartyRelation | `from`, `to` ref; `kind` enum `rename, merger, split, legal-successor`; `date`?; `source` |
| Region | `id`; `level` enum `province, kab, kota, kecamatan, village`; `names[]`; `codes[]` {`scheme` enum `bps, kemendagri, iso`, `code`, `from`, `to`}; `validFrom`, `validTo` |
| RegionLineage | `parent`, `child` ref; `kind` enum `split, merge, transfer`; `effective` date; `instrument` str |
| District | `id`; `election`; `body` enum; `name`; `magnitude` int; `includesOverseas` bool; `definitionSource` |
| DistrictMembership | `district`, `region` ref; `part` str? (for units finer than a region) |
| Contest | `id`; `election`; `district`?; `office`?; `round` int; `pollDate` date?; `status` enum `held, rerun, repeat-partial, annulled, postponed, not-held`; `supersedes` ref? |
| ContestStatistics | `dpt`, `dptb`, `dpk`, `votersVoting`, `ballotsUsed`, `validVotes`, `invalidVotes` int?; `turnoutPublished` number?; `turnoutDefinition` str; `level` enum |
| PartyResult | `contest`, `party`; `partyOnlyVotes` int?; `candidateVotesSum` int?; `partyTotalVotes` int?; `meetsThreshold` bool? (calculated); `seatsOfficial` int? |
| CandidateResult | `contest`, `party`?; `listPosition` int?; `name` str; `gender` enum?; `personalVotes` int?; `electedOfficial` bool?; `disqualified` {`date`, `basis`, `source`}? |
| TicketResult | `contest`; `ticketNumber` int?; `members[]` {`role` enum `head, deputy`, `name`}; `supportingParties[]`?; `independent` bool; `votes` int? |
| SeatAllocation | `contest`; `method`; `steps[]` {`order`, `party`, `divisor`, `quotient`}; `inputsVersion`. Calculated; never shown as official |
| Determination | `contest`; `instrument` str; `date`; `elected[]` {`candidacy`, `party`, `personalVotes`?}; `supersedes`? |
| Membership | `seatDistrict`; `candidacy`; `from`; `to`?; `startReason` enum `inducted, paw, court`; `endReason` enum `term-end, death, resignation, dismissal, court, other` |
| Replacement | `outgoing`, `incoming` membership ref; `date`; `instrument`; `source` |
| SourceDocument | `id` (`Snnn`); `url`; `retrieved`; `sha256`; `kind` enum `text, scan, html, api, gis`; `stage` enum `original, amended, court-ordered, preliminary`; `licenceStatus` |
| Provenance | `source`; `locator` (page, table, row); `method` enum `structured, text-layer, ocr, manual`; `verifiedBy` enum `reconciled, spot-checked, unchecked` |
| Correction | `id`; `target`; `field`; `original`; `replacement`; `reason`; `evidence[]`; `appliesTo` (document versions) |
| QualityFlag | `severity` enum `error, warning, info`; `code`; `target`; `details`; `fingerprint` |

### Amended results

Indonesian results are reissued after Constitutional Court rulings. A contest therefore holds figures by **document version**: the original determination, each amendment, and the court ruling that caused it. The application shows the latest determination and can show what changed. Figures from different versions are never summed together. [10-dpr-2024-reference.md](10-dpr-2024-reference.md) records a real case.

### Regions of analysis

District totals are also stored broken down by member region where a source publishes them. A region-level breakdown that does not sum to the district figure is flagged, not rescaled.

### Overseas voters

Overseas ballots belong to whichever district the law assigns them to. They are kept as a separate component (`component: "overseas"`) inside that district so that maps and totals stay consistent.

## Schema versioning

Each published file carries `schemaVersion` (integer) and `dataVersion` (date plus build hash). Renaming, removing or changing the meaning of a field increments `schemaVersion`; adding an optional field does not.

## File layout and row counts

Proposed, to be confirmed against real files:

```
data/build/index.json
data/build/dpr/2024/summary.json             national and district totals
data/build/dpr/2024/district/<slug>.json     candidates for one district, loaded on demand
data/build/regional/2024/<province>.json
```

| Dataset | Approximate rows per election | Basis |
|---|---|---|
| DPR party by district | 1,512 (2024) | 84 districts × 18 parties, verified |
| DPR candidates | order of 10,000 | assumption, not counted (G024) |
| DPD candidates | order of 700 | assumption (G024) |
| Presidential | 38 provinces, about 514 regencies and cities × 3 tickets | region count pending (G018) |
| Regional heads | several hundred contests per cycle, 2 to 8 tickets each | assumption (G024) |
| DPRD Kabupaten/Kota candidates | order of 200,000 | assumption (G024) |

A measurement on synthetic records (short keys, compact JSON) gave about 107 bytes per candidate: 10,000 candidates are about 1.1 MB (0.26 MB gzipped) and 200,000 are about 21 MB (about 5 MB gzipped). One election cycle of all legislative levels is therefore feasible on GitHub Pages if split by province. GitHub documents a 1 GB limit for a published Pages site and a recommended 1 GB for the source repository (S170); several DPRD cycles would approach neither if raw PDFs stay out of the repository.

## Examples (all synthetic)

### 1. DPR district, open-list proportional representation (2024 rules)

```json
{
  "synthetic": true,
  "contest": "dpr-2024:contoh-i",
  "magnitude": 3,
  "statistics": { "dpt": 1000000, "dptb": null, "dpk": null, "validVotes": 600000, "invalidVotes": null },
  "parties": [
    { "party": "party-a", "partyOnlyVotes": 40000, "candidateVotesSum": 260000, "partyTotalVotes": 300000,
      "meetsThreshold": true, "seatsOfficial": 2,
      "candidates": [
        { "listPosition": 1, "name": "Calon Satu", "personalVotes": 90000, "electedOfficial": true },
        { "listPosition": 2, "name": "Calon Dua", "personalVotes": 120000, "electedOfficial": true },
        { "listPosition": 3, "name": "Calon Tiga", "personalVotes": 50000, "electedOfficial": false }
      ] },
    { "party": "party-b", "partyOnlyVotes": 20000, "candidateVotesSum": 180000, "partyTotalVotes": 200000,
      "meetsThreshold": true, "seatsOfficial": 1, "candidates": [] },
    { "party": "party-c", "partyOnlyVotes": 10000, "candidateVotesSum": 90000, "partyTotalVotes": 100000,
      "meetsThreshold": false, "seatsOfficial": 0, "candidates": [] }
  ],
  "allocation": { "method": "sainte-lague-2019", "steps": [
    { "order": 1, "party": "party-a", "divisor": 1, "quotient": 300000 },
    { "order": 2, "party": "party-b", "divisor": 1, "quotient": 200000 },
    { "order": 3, "party": "party-a", "divisor": 3, "quotient": 100000 }
  ] }
}
```

`meetsThreshold` is set from national totals, not from this district. The third candidate list is abbreviated.

### 2. DPR district under an earlier method (quota with remainders)

```json
{
  "synthetic": true,
  "contest": "dpr-2014:contoh-ii",
  "magnitude": 4,
  "rules": { "listType": "open", "allocationMethod": "hare-largest-remainder" },
  "statistics": { "validVotes": 400000 },
  "quota": 100000,
  "parties": [
    { "party": "party-a", "partyTotalVotes": 210000, "quotaSeats": 2, "remainder": 10000, "seatsOfficial": 2 },
    { "party": "party-b", "partyTotalVotes": 130000, "quotaSeats": 1, "remainder": 30000, "seatsOfficial": 1 },
    { "party": "party-c", "partyTotalVotes": 60000, "quotaSeats": 0, "remainder": 60000, "seatsOfficial": 1 }
  ]
}
```

The method name is illustrative; the statutory rule for each election is in [02-electoral-system.md](02-electoral-system.md), and unverified methods are not implemented.

### 3. New Order result with appointed seats

```json
{
  "synthetic": true,
  "election": "dpr-1900",
  "competitiveness": "restricted",
  "seats": { "total": 100, "elected": 80, "appointed": 20 },
  "results": [ { "party": "party-x", "votes": 700000, "electedSeats": 55 } ],
  "appointments": [ { "group": "armed forces", "seats": 20, "partyResult": null, "votes": null,
                     "status": { "votes": "notApplicable" } } ]
}
```

Appointed seats are never merged into a party's elected total.

### 4. DPD province

```json
{
  "synthetic": true,
  "contest": "dpd-2024:provinsi-contoh",
  "magnitude": 4,
  "candidates": [
    { "number": 1, "name": "Senator Satu", "personalVotes": 500000, "electedOfficial": true },
    { "number": 2, "name": "Senator Dua", "personalVotes": 400000, "electedOfficial": true },
    { "number": 3, "name": "Senator Tiga", "personalVotes": 300000, "electedOfficial": true },
    { "number": 4, "name": "Senator Empat", "personalVotes": 200000, "electedOfficial": true },
    { "number": 5, "name": "Senator Lima", "personalVotes": 150000, "electedOfficial": false }
  ]
}
```

No party field: DPD candidates stand as individuals.

### 5. Two-round presidential election

```json
{
  "synthetic": true,
  "rounds": [
    { "contest": "pres-1900-r1", "outcome": "runoff",
      "tickets": [ { "ticketNumber": 1, "votes": 4500000 }, { "ticketNumber": 2, "votes": 3500000 },
                   { "ticketNumber": 3, "votes": 2000000 } ] },
    { "contest": "pres-1900-r2", "outcome": "elected",
      "tickets": [ { "ticketNumber": 1, "votes": 5600000 }, { "ticketNumber": 2, "votes": 4400000 } ] }
  ],
  "provinceTest": { "provinces": 30, "provincesAtOrAbove20Percent": null }
}
```

Each round is a separate contest; percentages are calculated from votes and stored separately from any published percentage.

### 6. Regional head contest against an empty box

```json
{
  "synthetic": true,
  "contest": "regent-2024:kabupaten-contoh",
  "status": "held",
  "tickets": [ { "ticketNumber": 1, "members": [ { "role": "head", "name": "Calon Bupati" },
                { "role": "deputy", "name": "Calon Wakil" } ], "votes": 45000 } ],
  "emptyBox": { "votes": 55000 },
  "statistics": { "validVotes": 100000 },
  "outcome": "empty-box",
  "followedBy": "regent-2025:kabupaten-contoh"
}
```

The empty box (*kotak kosong*) is not a candidate and has no ticket record.

### 7. PAW (interim replacement)

```json
{
  "synthetic": true,
  "seat": "dpr-2024:contoh-i",
  "memberships": [
    { "candidacy": "dpr-2024:contoh-i:party-a:1", "from": "1900-10-01", "to": "1901-03-15",
      "startReason": "inducted", "endReason": "resignation" },
    { "candidacy": "dpr-2024:contoh-i:party-a:3", "from": "1901-04-20", "to": null,
      "startReason": "paw", "endReason": null }
  ],
  "replacement": { "date": "1901-04-20", "instrument": "synthetic decision 1/1901", "source": null }
}
```

The election result is unchanged: the determination still lists the first member.
