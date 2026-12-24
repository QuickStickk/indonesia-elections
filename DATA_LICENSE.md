# Data licensing

The [MIT licence](LICENSE) covers the code and original documentation in this repository. It does **not** cover third-party data, documents, maps or images. Each keeps its own terms.

Position at 24 December 2026. This is a working assessment, not legal advice. Source IDs refer to [docs/SOURCES.md](docs/SOURCES.md).

**Committed KPU-derived data.** `data/dpr-2024/` and `data/transcriptions/` hold votes, seats and candidate names extracted from KPU decisions. The KPU files themselves are not committed.

## Rule for adding data

A file or transcription may be committed only when this table records its source, its licence or legal basis, and the attribution required. "Publicly downloadable" is not a licence. If redistribution is unresolved, keep the file out and link to it.

## Legal framework

| Instrument | Relevance | Source |
|---|---|---|
| Law 28/2014 on copyright, Art 41 | Lists material not protected, including ideas and data as such | S035 |
| Art 42 | No copyright in legislation, court decisions, open meetings of state bodies, state speeches and holy books | S035 |
| Art 43(b) | Reproducing and distributing material published by or for the government is not infringement unless protection is declared by law, stated on the work, or asserted at publication | S035 |
| Art 48 | Permits certain information uses with attribution | S035 |
| Law 14/2008 on public information | Right to obtain public information; users must cite the source; some categories are exempt | S036 |
| Law 27/2022 on personal data protection | Applies to candidate and member records | S037 |
| Law 4/2011 on geospatial information | Basic geospatial information is open; only government produces it | S038 |

Texts were read as transcriptions or landing pages. Election decisions of the KPU are not obviously "legislation" or "court decisions" under Art 42, and KPU pages carry a copyright notice, which may engage the exception in Art 43(b).

## Position by source

| Source | Stated terms | Position |
|---|---|---|
| Texts of laws and court decisions | Art 42 | Quotation and linking appear permitted |
| KPU decisions and annexes (S101-S104, S115, S116) | No reuse licence found; copyright notice on site | **Unconfirmed; published by owner decision.** See below |
| KPU open data portal (S110) | Free use without altering content, citing the source | **Unresolved for derived datasets**: "without altering" conflicts with transformation |
| data.go.id (S111) | Per dataset | Check each before use |
| ANTARA (S105, S107) | Publisher restricts reuse and automated indexing | Cite by link; do not copy |
| Other news sources | All rights reserved unless stated | Cite by link |
| geoBoundaries gbOpen (S143) | Per boundary record: ADM1 is ODbL; ADM2 is CC BY 3.0 IGO | ADM2 used. `data/dpr-2024/map.json` is derived from it and stays under CC BY 3.0 IGO: BPS, WFP and OCHA ROAP via geoBoundaries, dissolved and simplified by this atlas. ADM1 (share-alike) is not used |
| OCHA COD-AB (S144) | CC BY-IGO | Usable with attribution |
| OpenStreetMap (S147) | ODbL | Usable with attribution and share-alike |
| BIG (S145) | Terms not read | **Unresolved** |
| GADM (S146) | No redistribution or commercial use | **Never publish** |
| Wikipedia | CC BY-SA 4.0 | Discovery and cross-check only; do not import tables without attribution and share-alike review |
| Wikimedia Commons | Per file | Check each file |
| Party emblems and candidate photographs | Not assessed | Do not include |

Terms for BPS, the Constitutional Court, ANRI, the National Library and the Ministry of Home Affairs could not be read (G047).

Do not combine ODbL and CC BY-SA material in one output without review.

## Publication of DPR 2024 figures

On 24 December 2026 the repository owner decided to publish the DPR 2024 figures and candidate names from KPU decisions with attribution, without written permission from the KPU.

- Basis relied on: the figures are official election results; Law 28/2014 excludes data as such (Art 41) and permits use of government publications unless protection is declared (Art 43(b)).
- Risk accepted: KPU pages carry a copyright notice, which may engage the exception in Art 43(b). Attribution is not itself a licence. This is not legal advice.
- Attribution: Komisi Pemilihan Umum, Decisions 360/2024 (Annex III), 1060/2024 and 1206/2024, from jdih.kpu.go.id, accessed 24 December 2026, transformed by this atlas. No endorsement is implied.
- Objections: raise an issue in the repository; disputed data can be removed.

## Figures read from KPU documents for comparison

`data/official/figures.json` holds vote, seat and ballot figures typed or parsed from S172-S176, with page references and file hashes. The documents themselves are not committed, and no reuse licence for them has been found. The G040 decision of 24 December 2026 named DPR 2024 only. Later the same day the owner left the decision on these figures to the coding agent, which chose to publish the figures, with citations, but not the documents. KPU has not approved this.

## Province vote shares typed from pemilu.asia

`data/transcriptions/pemilu-asia.json`, and the province figures for the elections of 1955 and 1971 to 1987 in `data/history/elections.json`, are typed from chart images at S177. The site shows a copyright notice and no reuse licence was found. These figures are not covered by the MIT licence or by CC BY-SA 4.0. The chart images are not copied. Publishing them is a risk the project has chosen to take (G061).

## Historical data from Wikipedia

`data/history/` is extracted from English Wikipedia articles at fixed revisions (S171) and is licensed CC BY-SA 4.0, with attribution and a link on each page and the changes stated. Facts were not copied into the DPR 2024 data, and no ODbL material is combined with it. This covers the earlier instruction not to import tables without an attribution and share-alike review.

`data/dpr-2024/provinces.json` is derived from geoBoundaries ADM2 and is CC BY 3.0 IGO, like the district map.

## Personal data

- Never collect or publish identity numbers (NIK), addresses, contact details, dates of birth, religion or ethnicity, even where a source prints them.
- Candidate fields are limited to those listed with an electoral purpose in [docs/05-data-schema.md](docs/05-data-schema.md).
- Law 27/2022 treats some data, including criminal records, as specific personal data (S037, Art 4). Political affiliation is not listed there, but further articles are unread (G048).
- Provide a correction route through repository issues.

## Attribution when data is added

Record for each dataset: publisher, title, document number, address, access date, licence or legal basis, and a note that the atlas has transformed it where it has. The atlas is independent and must not imply endorsement by the KPU or any other body.
