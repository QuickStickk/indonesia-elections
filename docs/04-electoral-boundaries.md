# Historical electoral boundaries

Research cut-off: 24 December 2026. The availability tables below record the position before anything was built.

## Built: DPR 2024, class C

`python -m scripts.build_map` dissolves the simplified geoBoundaries ADM2 layer (S143, 2020, CC BY 3.0 IGO) into the 84 districts and writes `data/dpr-2024/map.json`.

- Composition: `data/mappings/districts-2024.json`, checked against S140 (G020).
- Names: `data/mappings/region-names-2024.json`, reviewed by hand. Three rows use older names for renamed regions (Kepulauan Tanimbar, Pasangkayu, Toba). Five non-administrative features are excluded (G022).
- Simplification is per district, with a small overlap to hide gaps, and drops islets under about 2 square kilometres. Outlines are not suitable for measurement or for deciding where a boundary lies.

## Finding

No official election-specific digital district geometry was found for any election. The Electoral Commission (KPU) defines districts in text, as a province or a list of regencies and cities (*kabupaten/kota*), and is reported to attach maps to its districting regulation (S149); those maps were not obtained as GIS data. District maps therefore have to be **built by dissolving administrative polygons**, and labelled as derived.

## Legal district definitions

| Election | Instrument | Read status |
|---|---|---|
| 2024 DPR | KPU Regulation 6/2023, Lampiran I (S140); Law 7/2023, Lampiran III, for the six Papua provinces (S141) | Read. 84 districts, 580 seats, 514 distinct regencies and cities |
| 2024 DPRD | Annexes of the same instruments | Partly inspected |
| 2019 DPR | Law 7/2017, Lampiran III | Annex not obtained. 80 districts reported (S151, secondary) |
| 2014 DPR | Law 8/2012 annex (S142) | Body read; annex pages are images, not read. 77 districts reported, secondary |
| 2009 DPR | Law 10/2008 annex | Not obtained |
| 2004 DPR | Law 12/2003 annex and KPU maps | Not obtained |
| 1999 DPR | Law 3/1999 | Not obtained |
| 1955, 1971-1997 | 1955 and New Order election laws | Not researched |

A Constitutional Court ruling (80/PUU-XX/2022) is reported to have moved district composition from the law's annex to KPU regulation. It was seen only in a search result (G021), so the KPU regulation is treated as operative for 2024 pending confirmation.

## Administrative geometry

| Source | Vintage and coverage | CRS | Features inspected | Identifiers | Licence | Assessment |
|---|---|---|---|---|---|---|
| geoBoundaries gbOpen ADM1 (S143) | 2017, OpenStreetMap-derived | CRS84 | 34 provinces | name, ISO 3166-2 | ODbL 1.0 | Pre-2022 provinces; share-alike |
| geoBoundaries gbOpen ADM2 (S143) | 2020, from BPS, WFP, OCHA | CRS84 | 519 | name only | CC BY 3.0 IGO | Best open candidate found; 159 MB before simplification |
| OCHA COD-AB (S144) | dated 2020 | not inspected (only the XLSX gazetteer was read) | admin1 34, admin2 522, admin3 7,069, admin4 81,912 | P-codes | CC BY-IGO | Useful code list; geometry 376-466 MB, not downloaded |
| Badan Informasi Geospasial (S145) | current national base data | not inspected | none | Kemendagri and BPS codes (per third party, S148) | **Not found** | Authoritative, but the portal is a script-rendered application and no terms were read |
| GADM (S146) | various | | none | | Redistribution and commercial use not allowed | **Do not use** |
| OpenStreetMap (S147) | current, editable | WGS 84 | none directly | OSM relations | ODbL 1.0 | Fallback; history is not an electoral vintage |

The three open counts for second-level units (519, 522) do not match the 514 regencies and cities named in the 2024 districting regulation. The extra features have not been identified (G022). Water bodies and other non-administrative polygons are a likely cause but this is not verified.

### Codes

BPS (Statistics Indonesia) and Kemendagri (Ministry of Home Affairs) use different region codes. Both are stored, mapped through a reviewed table with validity dates. Neither geoBoundaries layer carries them.

## Region splits (*pemekaran*)

| Point in time | Provinces | Regencies and cities | Status |
|---|---|---|---|
| 1999 election | reported 27 (including East Timor) | not confirmed | Secondary, unverified |
| 2004 election | 32 | about 440 reported at December 2003 (S150) | Secondary |
| 2009 election | 33 | 497 reported (S150) | Secondary |
| 2014 election | 33 or 34 depending on date | not confirmed | Unverified |
| 2019 election | 34 | 514 reported | Secondary |
| 2024 election | 38 | 514 named in the districting regulation | Verified (S140) |

Four provinces were created in Papua in 2022 (Papua Selatan, Papua Tengah, Papua Pegunungan and Papua Barat Daya). Three were established by Laws 14, 15 and 16 of 2022; the law creating Papua Barat Daya has not been confirmed (G023). Because DPR districts are lists of regencies and cities, a 2020 regency layer can in principle build the 2024 districts, subject to a name-by-name check. It cannot be assumed to fit 2014 or earlier.

## Derivation classes

| Class | Meaning |
|---|---|
| A | Official election-specific digital district boundaries |
| B | Built from vintage-correct official administrative geometry and the legal district definition |
| C | Built from later or third-party geometry with documented adjustments |
| D | Estimated or reconstructed |
| E | None suitable at present |

## Availability by election

"Built" counts are zero: nothing has been constructed yet.

| Election | Files held | Vintage needed | Authority and format of candidate geometry | Features inspected | Join feasibility | Licence | Reconstruction | Class now | Recommended display |
|---|---|---|---|---|---|---|---|---|---|
| DPR 1955, Konstituante 1955 | none | 1955 | none identified | 0 | unknown | unknown | full | E | Tables; no map |
| DPR 1971-1997 (six) | none | each year | none identified | 0 | unknown; East Timor present 1977-1997 | unknown | full | E | Province table or tile grid |
| DPR 1999 | none | 1999 | later regency layer with splits reversed | 0 | low until lists are read | CC BY 3.0 IGO if geoBoundaries | dissolve and un-split | E (C possible) | District grid |
| DPR 2004 | none | 2004 | as above | 0 | low to medium | as above | as above | E (C possible) | District grid |
| DPR 2009 | none | 2009 | as above | 0 | medium | as above | as above | E (C possible) | District grid |
| DPR 2014 | none | 2014 | 2020 layer | 519 (not joined) | medium to high; annex is images | CC BY 3.0 IGO | dissolve | E (C expected) | District grid, then derived map |
| DPR 2019 | none | 2019 | 2020 layer | 519 (not joined) | high once the annex is obtained | CC BY 3.0 IGO | dissolve | E (C expected) | Derived map |
| DPR 2024 | district lists transcribed (draft) | 2024 | 2020 layer (C); BIG current (B) if terms allow | 519 (not joined) | high: 514 names listed | CC BY 3.0 IGO; BIG unresolved | dissolve | E (C expected, B possible) | Derived map with Java and Jakarta inset |
| President 2004-2024 | none | each year | province and regency layers | 34 / 519 | high for province 2019-2024 layouts | as above | minimal at province level | E (C expected) | Province map with split handling |
| DPD 2004-2024 | none | each year | province layer | 34 | high | as above | new provinces for 2024 | E (C expected) | Province map |
| DPRD Provinsi and Kabupaten/Kota | none | each year | districts below regency level (*kecamatan*) or villages | 0 | unknown | unknown | heavy | E | Tables |
| Regional heads | none | each election date | province and regency layers | 34 / 519 | medium | CC BY 3.0 IGO | per-cycle vintage | E (C expected) | Region map |

## Matching strategy

1. Transcribe each election's district definition into a table of `district, region, partial?`.
2. Map region names to our region IDs through a reviewed table. No fuzzy matching at build time.
3. Check that every region exists on the poll date using the lineage records.
4. Dissolve member polygons; check that the result covers every region exactly once.
5. Simplify with shared topology and confirm that no island or district disappears.
6. Record source files, hashes, mapping version and derivation class in the output.

Unmatched results stay in tables. Overseas voters are listed inside their legal district (for 2024, DKI Jakarta II) and noted on the map.

## Display and performance

These are design proposals, not measurements.

- Ship one simplified TopoJSON per election and level, loaded on demand. A province-and-regency layer is expected to be a few megabytes at most after simplification; this is untested (G025).
- Keep a minimum visible size for small islands rather than letting simplification remove them.
- Use a simple equirectangular or Mercator projection near the equator. Offer a Java inset and a Jakarta inset, since many districts are small and dense there.
- Provide a district or seat grid as a first-class view, not only as a fallback.
- Village-level geometry is out of scope for the browser.
