# DPR 2024 implementation reference

Research cut-off: 24 December 2026. This is the reference case for the first pipeline. Figures are facts cited from the sources named; no source file is committed to this repository.

## Summary

| Item | Value | Status | Source |
|---|---|---|---|
| Poll date | 14 February 2024 | Secondary only; the schedule regulation has not been read | S108, S109 |
| Provinces | 38 | Consistent across sources; presidential annex lists 38 plus overseas | S102 |
| Electoral districts | 84 | Verified | S102, S103 |
| Seats | 580 | Verified (sum of district magnitudes and of listed members) | S103 |
| National parties | 18 | Verified | S102 |
| National valid votes, as first determined | 151,796,631 | Verified and reconciled | S102 |
| National valid votes, after court-ordered recapitulation | 151,793,293 | Secondary report of Decision 1050/2024, reconciled with district tables of Decision 1060/2024 | S105 |
| Parties at or above 4% | 8 | Verified on both versions | S102, S105 |
| Aceh local parties | 6 expected; they contest only Aceh's regional legislatures | Not verified (G013) | |
| Registered voters (DPT) | 204,807,222 reported, including overseas | Secondary; Decision 857/2023 not read | S107 |
| DPR turnout | 81.14% reported | Search excerpt only, and another excerpt gives 81.42% | S109 |
| Invalid ballots, DPTb, DPK, ballots used | Not obtained | G012 | |
| Overseas voting district | DKI Jakarta II (Jakarta Pusat, overseas and Jakarta Selatan; 7 seats) | Verified in the districting regulation; overseas vote figures not separated out (G014) | S140 |

## District magnitude

From the member determination (S103):

| Seats in district | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|
| Districts | 11 | 5 | 1 | 15 | 14 | 19 | 8 | 11 | 84 |
| Seats | 33 | 20 | 5 | 90 | 98 | 152 | 72 | 110 | 580 |

The district composition in Lampiran I of KPU Regulation 6/2023 (S140) was transcribed separately. Its 84 districts match Decision 1206/2024 by name and magnitude, and it lists 514 distinct regencies and cities with no duplicates. The transcription is a working draft outside the repository and has not been checked name by name (G020).

## Party votes and seats

Votes "as first determined" are from Annex II of Decision 360/2024 (S102). The right-hand vote column is the national figure reported after Decision 1050/2024 (S105). Shares use the first column. Seats are from the member determination, Decision 1206/2024 (S103).

| No. | Party | Votes, first determination | Share | Seats | Votes after court rulings (secondary) |
|---|---|---|---|---|---|
| 3 | PDI Perjuangan | 25,387,279 | 16.72% | 110 | 25,384,673 |
| 4 | Golkar | 23,208,654 | 15.29% | 102 | 23,208,488 |
| 2 | Gerindra | 20,071,708 | 13.22% | 86 | 20,071,345 |
| 1 | PKB | 16,115,655 | 10.62% | 68 | 16,115,358 |
| 5 | NasDem | 14,660,516 | 9.66% | 69 | 14,660,328 |
| 8 | PKS | 12,781,353 | 8.42% | 53 | 12,781,241 |
| 14 | Demokrat | 11,283,160 | 7.43% | 44 | 11,283,053 |
| 12 | PAN | 10,984,003 | 7.24% | 48 | 10,984,639 |
| 17 | PPP | 5,878,777 | 3.87% | 0 | 5,878,708 |
| 15 | PSI | 4,260,169 | 2.81% | 0 | 4,260,108 |
| 16 | Perindo | 1,955,154 | 1.29% | 0 | 1,955,131 |
| 7 | Gelora | 1,281,991 | 0.84% | 0 | 1,282,000 |
| 10 | Hanura | 1,094,588 | 0.72% | 0 | 1,094,599 |
| 6 | Buruh | 972,910 | 0.64% | 0 | 972,898 |
| 24 | Ummat | 642,545 | 0.42% | 0 | 642,550 |
| 13 | PBB | 484,486 | 0.32% | 0 | 484,487 |
| 11 | Garuda | 406,883 | 0.27% | 0 | 406,884 |
| 9 | PKN | 326,800 | 0.22% | 0 | 326,803 |
| | **Total** | **151,796,631** | | **580** | **151,793,293** |

The threshold on the first determination is 6,071,865.24 votes. PPP is below it in both versions.

## Governing instruments

| Instrument | Content | Read status |
|---|---|---|
| Law 7/2017, as amended by Government Regulation in Lieu of Law 1/2022, enacted as Law 7/2023 | Election law | Partly read, see [02-electoral-system.md](02-electoral-system.md) |
| KPU Decision 360/2024, 20 March 2024 (S101) | National results | Main text is image-only and unread; Annex II read |
| KPU Decision 1050/2024, 28 July 2024 (S104) | First amendment, after Constitutional Court rulings | Text inspected; figures taken from S105 |
| KPU Decision 1060/2024 (S104) | Second amendment; replaces the DPR candidate annex | Inspected, not reconciled |
| KPU Decision 1192/2024 (S104) | Third amendment, mainly regional legislatures | Inspected, not reconciled |
| KPU Decision 1206/2024, 25 August 2024 (S103) | Elected DPR members | Read |
| KPU Regulation 6/2023 (S140) | District composition and magnitude | Lampiran I read |
| KPU Decision 857/2023 (S107) | Final voter list | Not read |

The Court ordered recapitulation affecting DPR results in Banten II, Jawa Timur IV and Kalimantan Timur, according to S105. The rulings themselves have not been read (G015).

## Checks performed

Performed on 24 December 2026 with temporary scripts that are not part of the repository.

1. Annex II, pages 1 to 6, carry a text layer. Page 7 is a scan without text and was transcribed by hand.
2. For all 18 parties, each page's carried-forward and district figures add to the carried total, and the seventh page adds to the printed final total.
3. All 84 district columns add to the printed district totals. The grand total is 151,796,631.
4. Sainte-Lague allocation (divisors 1, 3, 5, ...) among the eight parties above the threshold, using the first-determination district votes and the magnitudes in Decision 1206/2024, gives the same seats per party as that decision **in all 84 districts**. No district had a tie at the last seat.
5. The post-ruling party figures in S105 sum to 151,793,293, which is 3,338 fewer than the first determination.

Limits: the text layer on pages 1 to 6 is itself derived from scans, so matching totals are strong evidence but not proof of every digit. The allocation uses pre-amendment votes; no check has been made with amended district votes. Candidate votes and party-only votes have not been extracted in full.

6. Annex III (S116) has a text layer showing, for each party in a district, the party-only votes, each candidate's votes and the total. In a trial with a deliberately simple parser, party-only plus candidate votes equalled the printed total in 335 party blocks. The parser detected only 540 of 1,512 expected blocks and 205 of those did not add, apparently because it missed lines. This supports the composition rule but does not verify the annex.

## Pipeline results

`python -m scripts.build_dpr_2024`, run on 24 December 2026 with Annex III of Decision 360/2024 (S116), Decision 1060/2024 (S104) and Decision 1206/2024 (S103). The second amendment replaces the candidate tables of Banten II, Jawa Timur IV and Kalimantan Timur.

- All 1,512 party-and-district blocks reconcile: party-only plus candidate votes equals the printed total. 1,507 are read from the text layer; 5 are on two scanned pages and were transcribed by hand.
- Before the amendment, all 18 parties' district totals equal the national figures of the first determination (151,796,631).
- After it, all 18 equal the post-ruling figures (151,793,293). This confirms the figures first taken from S105.
- 84 districts, 580 seats and 580 elected members. Every member's votes equal the amended candidate table.
- Sainte-Lague allocation matches the determined party seats in all 84 districts, with no tie.
- 9,917 candidate records.

The build reported no findings. Limits: the five transcribed blocks depend on one reading of the page images, though each adds to its printed total and the national totals close. Candidate names were not compared letter by letter between documents. Decisions 1050 and 1192 were not parsed.

## Source files examined

Downloaded from `https://jdih.kpu.go.id/data/data_kepkpu/<file>` on 24 December 2026.

| File | Bytes | SHA-256 |
|---|---|---|
| `2024kpt360.pdf` | 541,057 | `ef75cc6840d9b172dccd7a02b646ff485d5305c2e6ef3700b9e410d0ecc2d0d1` |
| `2024kpt360_L2.pdf` | 16,683,339 | `1925e374c8fd6cb279677253e42729d5b7b7a5e48172e811c47f156c299f2a64` |
| `2024kpt360_L3.pdf` | 17,297,428 | `1c2d9680395ec378ee314441769ef91b526e5cad5d254e09f96da52750f84a8c` |
| `2024kpt1050.pdf` | 1,396,486 | `66b3777860f4481bf3cc0a500b29a1dd7cd854418098c53b732404c8d3953b77` |
| `2024kpt1060.pdf` | 1,074,452 | `bf17505f12c23d93dbe106c32acd2b2165ea8563f41584bc61bf235c7b61b9d6` |
| `2024kpt1192.pdf` | 9,692,848 | `375c9f5dcceadb452c40857a329ecd0e858e6c05ea1a1d628eb6c95dacb615a8` |
| `2024kpt1206.pdf` | 7,657,336 | `abc26e5aa63f68484162f8e04b99b92d82051b390c41bdd2344b259b7b1a22ff` |

## Required before publishing DPR 2024

- Obtain voter and ballot statistics (G012).
- Obtain KPU confirmation of reuse; publication rests on the owner's decision (G040).
