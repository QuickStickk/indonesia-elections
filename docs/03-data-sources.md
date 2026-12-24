# Data sources

Assessment at 24 December 2026. Source IDs refer to [SOURCES.md](SOURCES.md), which holds links and per-source status.

## Summary

- The strongest source found for 2024 is the KPU decision series with its annexes: official, detailed, and partly machine-readable (S101-S104, S116).
- No complete, verified, openly licensed dataset of district-level results was found for any election.
- The reuse position for KPU documents is unresolved, so no result file is committed.
- Coverage before 2024 has barely been investigated at source-document level.

## Source hierarchy

1. KPU decisions and official recapitulations.
2. Official legal databases (JDIH, BPK).
3. Constitutional Court rulings and records.
4. DPR, DPD and MPR records.
5. Bawaslu and DKPP.
6. BPS, Kemendagri and BIG for regions and geography.
7. National Archives (ANRI) and the National Library.
8. Academic institutions and election research bodies, including Perludem.
9. Established databases and news organisations.
10. Community datasets.
11. Wikipedia, for discovery and cross-checking only.

A higher source wins for the same counting stage. A later amendment or court-ordered recapitulation supersedes an earlier decision; both are kept.

## Access problems

From the research environment:

| Outcome | Sites |
|---|---|
| Refused automated access (403) | mkri.id (some documents), dpr.go.id, bps.go.id, anri.go.id, peraturan.bpk.go.id (some pages) |
| No connection | infopemilu.kpu.go.id, pemilu2024.kpu.go.id, perludem.org |
| Reachable | jdih.kpu.go.id, opendata.kpu.go.id, data.go.id, kpu.go.id, several ministry legal databases |

No access control was bypassed. These sites may be reachable from a browser or from Indonesia; that should be tried by a person before concluding that data is unavailable.

## Kinds of data that must not be mixed

| Kind | Treatment |
|---|---|
| KPU determination and amendments | Published results |
| Court-ordered recapitulation | Published results, superseding, with history |
| Sirekap images and displays (S113) | Not certified; never an input |
| Community scrapes of Sirekap | Not an input |
| Quick counts | Out of scope |
| News figures | Cross-check only, labelled when nothing better exists |

## Coverage matrix

Key: **A** available in an official document examined; **X** extracted and reconciled; **R** reported by a secondary source; **?** not established; **-** not applicable.

| Data | DPR 2024 | DPR 2019 | DPR 2014 | DPR 2009 | DPR 2004 | DPR 1999 | DPR 1971-1997 | 1955 |
|---|---|---|---|---|---|---|---|---|
| Candidate names | A | ? | ? | ? | ? | ? | ? | ? |
| Party-only votes | A | ? | ? | ? | ? | - to check | - to check | ? |
| Candidate votes | A | ? | ? | ? | ? | - to check | - | ? |
| Party totals by district | X (first determination) | ? | ? | ? | ? | ? | ? | ? |
| National party totals | X | R | R | R | R | R | R | R |
| Elected members | A | ? | ? | ? | ? | ? | ? | ? |
| Registered voters | R | ? | ? | ? | ? | ? | ? | ? |
| Turnout | R | ? | ? | ? | ? | ? | R | R |
| Invalid ballots | ? | ? | ? | ? | ? | ? | ? | ? |
| Lowest level found | District | National | National | National | National | National | National | National |
| Format | PDF, partly scanned | web | web | web | web | web | web | web |
| District definitions | A | ? | ? (image annex) | ? | ? | ? | ? | ? |
| Membership changes (PAW) | ? | ? | ? | ? | ? | ? | ? | ? |
| Reuse position | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved |

| Data | President 2024 | President 2004-2019 | DPD 2024 | DPD 2004-2019 | DPRD all years | Pilkada 2024 | Pilkada 2005-2020 |
|---|---|---|---|---|---|---|---|
| Candidate names | A | R | ? | ? | ? | ? | ? |
| Candidate or pair votes | A (by province) | R (national) | A (annex with text, unread in detail) | ? | ? | ? | ? |
| Party votes | - | - | - | - | A for 2024 (annexes not examined in detail) | - | - |
| Winners | A | A or R | ? | ? | ? | ? | ? |
| Registered voters and ballots | ? | ? | ? | ? | ? | ? | ? |
| Lowest level found | Province | National | Province | none | none | none | none |
| Reuse position | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved | unresolved |

"- to check" marks cases where the voting system of the time may make the field not applicable; this needs confirmation from the law.

## Main candidate inputs by election

| Election | First choice | Fallback | Priority |
|---|---|---|---|
| DPR 2024 | S102, S103, S116 and amendments S104 | S105 for cross-check | Now |
| President 2024 | Annex I of Decision 360/2024 | S068 | Early |
| DPD 2024 | Annex IV of Decision 360/2024 | | After President |
| DPR 2019 | KPU 2019 determination and annexes (to locate) | S110, S111 datasets | After 2024 |
| DPR 2004-2014 | KPU decisions (to locate); KPU publications; ANRI | S054-S056 | Later |
| 1955, 1971-1999 | KPU, ANRI, National Library, academic works | S077 | Later |
| Regional heads | KPU regional decisions; per-region JDIH | | Later |

## Leads not yet examined

- KPU provincial JDIH sites for regional results.
- Perludem data projects.
- ANRI and National Library holdings for 1955 and New Order returns.
- Standard academic works on the 1955 and New Order elections.
- Ina-Geoportal terms and downloads (S145).

## Metadata recorded for each acquired file

Publisher, title, document number, address, access date, byte size, SHA-256, counting stage, version, extraction method, page locators, licence position and known problems.
