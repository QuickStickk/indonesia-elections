# Proposed data validation

Status: design only. No validator or tests exist yet. Field names follow [05-data-schema.md](05-data-schema.md).

## Severity

| Level | Effect | Use |
|---|---|---|
| Error | Build fails | The data cannot be true as stored, or a documented rule is broken without a recorded exception |
| Warning | Build passes only if the warning is in the reviewed baseline | A real discrepancy in a source that has been seen and left visible |
| Information | Reported | Coverage, known absences, version differences |

A **documented exception** is a record naming the rule, the target, the evidence and the reason. It silences one finding, not a rule.

## Reconciliation equations

Each equation applies only where the source defines the terms that way and all terms are present. A missing term makes the check "not run", which is reported, never "passed".

| Code | Equation | Severity on failure |
|---|---|---|
| `V01` | `partyTotalVotes = partyOnlyVotes + Σ personalVotes` for each party in a district | Warning on source data; error on our transformations |
| `V02` | `validVotes = Σ partyTotalVotes` (legislative) or `Σ ticket votes + emptyBox` | Warning |
| `V03` | District figure `= Σ member-region figures + overseas component` | Warning |
| `V04` | National figure `= Σ district figures` for one document version | Error if the published national figure is from the same document |
| `V05` | `ballotsUsed = validVotes + invalidVotes` | Warning |
| `V06` | `turnout = votersVoting / (stated base)`, using the source's definition | Warning beyond rounding tolerance |
| `V07` | `Σ seatsOfficial = magnitude` per district | Error |
| `V08` | `Σ magnitude = statutory seat total` for the body and election | Error |
| `V09` | Columns and rows of a transcribed table match its printed totals and carried-forward totals | Error; extraction is rejected |

## Electoral invariants

| Code | Check | Severity |
|---|---|---|
| `E01` | Threshold applied to national valid votes; a party below it has no DPR seat | Error unless documented |
| `E02` | Threshold is not applied to DPRD or DPD | Error |
| `E03` | Recomputed allocation equals the official seats per party and district, using the method and inputs of the same document version | Warning, with the divisor steps attached |
| `E04` | A tie at the last seat is flagged; no tie-break is applied without a cited rule | Warning |
| `E05` | Elected candidates per party equal the party's seats | Error unless documented (death, disqualification, party action, court ruling) |
| `E06` | An elected candidate outranked in personal votes by an unelected colleague in the same list | Information under open list; expected under closed list |
| `E07` | Allocation method and threshold exist for the election's effective range | Error |
| `E08` | Presidential winner satisfies the national majority and provincial distribution rule, or a second round or cited exception exists | Error |
| `E09` | Regional head winner satisfies the rule in force, including the empty-box and Jakarta majority cases | Warning |
| `E10` | DPD province returns the statutory number of members | Error |
| `E11` | Appointed seats are recorded separately and carry no votes | Error |
| `E12` | Indirect selections carry no popular-vote fields | Error |

## Record, identity and geography checks

| Area | Checks |
|---|---|
| Schema | Required fields, types, enumerations, `schemaVersion` |
| Numbers | Counts are non-negative integers; `0` versus `null` consistent with `status`; percentages derived, not typed in |
| Dates | ISO format; poll date inside the election period; replacements after induction |
| Duplicates | Unique identifiers; no repeated party in a district; no repeated list position |
| Parties | Every label maps to exactly one reviewed party record; renames and successors recorded, never guessed |
| Candidates | No cross-election identity link without a reviewed record |
| Codes | BPS and Kemendagri codes mapped explicitly, valid on the election date |
| Geography | No unmatched or doubly matched district in a map join; every region exists on the poll date; derived geometry marked derived |
| Geometry | Rings closed and valid; coordinate reference system declared; feature count as expected; small islands retained after simplification |
| Sources | SHA-256 matches; document stage recorded; licence status recorded before publication |
| Extraction | Method recorded; OCR or text-layer values accepted only when `V09` passes; illegible values are `null` |
| Document versions | Original, amended and court-ordered figures are not mixed within a total |
| Privacy | No 16-digit identity numbers, addresses, phone numbers, emails or birth dates in published files |

## Conflicting official documents

1. A later amendment or court-ordered recapitulation supersedes the earlier decision for display.
2. Both remain stored with their document version.
3. A court ruling that orders a change not yet reflected in any published recapitulation is a quality flag, not an edit.
4. Where two official bodies publish different figures for the same stage, the electoral commission's decision is shown, the other is recorded, and the difference is listed.

## Comparison status

A national record compared with an official publication is "matches" only if every item compared had an official figure and all are equal, "partly checked" if none differ but some had no official figure, "differs" if any differ, and "not checked" otherwise. Where possible the comparison also records whether each side's party or candidate votes add to its own total. A total that does not add up shows that a publication has an error; it does not show which figure is right, and no value is replaced.

## Corrections

Corrections are overlays applied at build time, following the pattern proven in Malaysia Election Atlas: stable ID, target, field, expected original value, replacement, evidence links, evidence level, visible note. If the original value no longer matches, the build fails. Source files are never edited to make a check pass.

## Reports and baselines

- `validation-report.json` (machine-readable) and a generated Markdown discrepancy page.
- A committed warning baseline with per-code ceilings and value-sensitive fingerprints: a new or changed discrepancy fails the build even when the count is unchanged.
- Published pages show a flag on any affected district.

## Planned tests

| Test | Kind |
|---|---|
| Sainte-Lague, quota and largest-remainder functions against hand-worked synthetic cases, including ties and thresholds | unit |
| DPR 2024 fixture: 84 districts, 580 seats, totals and allocation as recorded in [10-dpr-2024-reference.md](10-dpr-2024-reference.md) | regression |
| Table parser rejects a transcription with a broken column or carried total | unit |
| Correction guard fails when the original value changes | unit |
| Privacy scan over built files | build check |
| Committed build output equals a fresh build | CI |
| Map join coverage per election against reviewed floors | CI |
| Browser smoke test of the staged site under a subpath | CI |
