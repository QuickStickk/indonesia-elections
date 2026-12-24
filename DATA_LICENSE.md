# Data licensing

The [MIT licence](LICENSE) covers the code and original documentation in this repository. It does **not** cover third-party data, documents, maps or images. Each keeps its own terms.

Position at 24 December 2026. This is a working assessment, not legal advice. Source IDs refer to [docs/SOURCES.md](docs/SOURCES.md).

**No third-party data file is currently committed.** `data/` holds a party register, national totals already quoted in the documentation, and file addresses with hashes. Extracted KPU votes and candidate names are kept in an ignored folder until reuse is confirmed.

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
| KPU decisions and annexes (S101-S104, S115) | No reuse licence found; copyright notice on site | **Unresolved.** Figures are facts, but do not commit the files. Publishing transcribed figures needs the owner's decision or KPU confirmation (G040) |
| KPU open data portal (S110) | Free use without altering content, citing the source | **Unresolved for derived datasets**: "without altering" conflicts with transformation |
| data.go.id (S111) | Per dataset | Check each before use |
| ANTARA (S105, S107) | Publisher restricts reuse and automated indexing | Cite by link; do not copy |
| Other news sources | All rights reserved unless stated | Cite by link |
| geoBoundaries gbOpen (S143) | Per boundary record: ADM1 is ODbL; ADM2 is CC BY 3.0 IGO | Usable with attribution; ODbL adds share-alike |
| OCHA COD-AB (S144) | CC BY-IGO | Usable with attribution |
| OpenStreetMap (S147) | ODbL | Usable with attribution and share-alike |
| BIG (S145) | Terms not read | **Unresolved** |
| GADM (S146) | No redistribution or commercial use | **Never publish** |
| Wikipedia | CC BY-SA 4.0 | Discovery and cross-check only; do not import tables without attribution and share-alike review |
| Wikimedia Commons | Per file | Check each file |
| Party emblems and candidate photographs | Not assessed | Do not include |

Terms for BPS, the Constitutional Court, ANRI, the National Library and the Ministry of Home Affairs could not be read (G047).

Do not combine ODbL and CC BY-SA material in one output without review.

## Personal data

- Never collect or publish identity numbers (NIK), addresses, contact details, dates of birth, religion or ethnicity, even where a source prints them.
- Candidate fields are limited to those listed with an electoral purpose in [docs/05-data-schema.md](docs/05-data-schema.md).
- Law 27/2022 treats some data, including criminal records, as specific personal data (S037, Art 4). Political affiliation is not listed there, but further articles are unread (G048).
- Provide a correction route through repository issues.

## Attribution when data is added

Record for each dataset: publisher, title, document number, address, access date, licence or legal basis, and a note that the atlas has transformed it where it has. The atlas is independent and must not imply endorsement by the KPU or any other body.
