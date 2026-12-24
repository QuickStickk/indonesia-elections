# Technical architecture

Status: the DPR 2024 data scripts and a first website are implemented; the rest is recommendation. The site as built is flat: `js/main.js`, `views.js`, `hemicycle.js`, `parties.js` and `dom.js`, without the `core/` and `id/` split proposed below. There are no JavaScript unit tests because Node is not in use; calculations are done and tested in Python, and `test/smoke.py` checks the pages.

## Reference: Malaysia Election Atlas

Reviewed at commit `5a1e513d703e3b9763024f184bc9803848da5b76` on `main`, dated 22 December 2026 (S001). The assessment is from reading the code; its build and tests were not run.

The described features are present: federal and state results, an SVG seat map with a seat-grid fallback, vintage-aware boundaries, election selection, candidate results, coalition and party views, a majority line and coalition builder, comparisons, trend charts, a searchable seat list, state in the URL hash, light and dark themes, a static Python-built JSON pipeline, source correction overlays with value guards, a warning baseline with fingerprints, unit tests, a Playwright smoke test and a GitHub Actions deployment that publishes the exact tested folder.

### Practices to retain

- Static site, no runtime dependencies, no build step for the browser code.
- Preserved sources, committed build output, and a CI check that they agree.
- Value-guarded correction overlays with evidence.
- Warning ceilings plus row-level fingerprints.
- Boundary source lock with hashes, join floors and documented unmatched seats.
- Building the site once, testing that folder, and deploying that folder.
- Licence-by-dataset documentation.

### Practices to change

- `build_data.py` is a single file of about 1,400 lines mixing parsing, auditing, corrections and output. Split by responsibility.
- Election-specific constants (years allowing name matching, region sets, renamed coalitions) sit in frontend code. Move them into reviewed data files.
- Licensing of some imports was settled after import. Here, licence position is a gate before commit.
- Results are source imports not checked against gazettes. Here, the official document is the primary source from the start.

### Comparison

| Component | Source file | Existing assumption | Suitability | Adaptation | Difficulty | Risk |
|---|---|---|---|---|---|---|
| Tallies and majority | `js/lib.js` | One winner per seat row; count rows | Unsuitable | Sum `seats` per party per district; majority from the statutory total | Medium | Silent wrong totals if copied |
| Candidate share | `js/lib.js` | Share of one contest's valid votes | Partial | Distinguish party total, party-only and personal votes | Medium | Double counting |
| Audit messages | `js/lib.js` | Fixed flag types about majorities and winners | Pattern only | New flag catalogue | Low | |
| Escaping, safe URLs, number formatting | `js/lib.js` | `en-MY` locale | Good | Change locale; keep | Low | |
| Fetch cache | `js/data.js` | One JSON per election | Good | Add per-district lazy loading | Low | |
| Boundary plan and vintage choice | `js/data.js` | Latest vintage at or before the election; older layers as uncoloured proxies | Partial | Vintage is per election, declared in data; no automatic "latest at or before" | Medium | Wrong geography after splits |
| Seat-to-shape joins | `js/data.js` | Seat code or unique name | Unsuitable | Join by our district ID written at build time; no runtime matching | Low | |
| Election comparison | `js/data.js` | "Seat changed hands" | Unsuitable | Party vote and seat change; district comparison only where composition is identical | High | False swings |
| SVG map | `js/map.js` | Fixed cosine at 4.2 degrees; Peninsular and Borneo layout; one colour per seat | Partial | Keep pan, zoom, keyboard and grid; new projection constants, insets, multi-seat colouring (dots or stacked bars) | Medium to high | Dense Java; many small islands |
| TopoJSON decoder | `js/topojson.js` | Polygons | Good | Reuse | Low | |
| Theme | `js/theme.js`, `css/style.css` | | Good | Reuse, new storage key | Low | |
| Palette and contrast helpers | `js/palette.js` | Malaysian party colours from Wikipedia and own choices | Helpers only | New party colour table with a documented source and contrast checks | Low | Parties with similar colours |
| Trend chart | `js/trend.js` | Coalition seat stacks with majority line | Partial | Party seat stacks; mark system changes and appointed seats | Medium | Misleading continuity |
| Coalition builder | `js/ui.js`, `js/main.js` | First-past-the-post seats in stable blocs | Defer | See below | | Editorial risk |
| URL state | `js/main.js` | Hash path plus query | Good | New routes: election type, year, district | Low | |
| Data build | `scripts/build_data.py` | CSV per constituency | Pattern only | Rewrite | High | |
| Boundary build | `scripts/build_boundaries.py` | Fetch ready-made election TopoJSON | Partial | Keep validation and locking; add dissolve and simplify | High | New dependency |
| Staging and CI | `scripts/assemble_site.py`, `.github/workflows/` | | Good | Adapt paths | Low | |

The Malaysian repository is MIT-licensed by the same owner, so code may be copied with its notice. No runtime dependency is created.

### Coalition builder

Not recommended for the first release. In Indonesia, the coalition that nominated a presidential ticket, the parties supporting a government and the composition of legislative groups (*fraksi*) differ from each other and change within a term, and legislative votes are not pooled by coalition. A neutral "add up any parties' seats" tool against the 580-seat total could be offered later, without predefined blocs.

## Recommended repository structure

Directories are created only when they gain content.

```
index.html  css/  js/
  js/core/        generic: fetching, URL state, map, charts, formatting
  js/id/          Indonesian electoral presentation
scripts/
  sources/        one acquisition module per source family
  rules/          allocation methods and thresholds, versioned
  build_data.py  build_boundaries.py  build_index.py  validate.py  assemble_site.py
data/
  source/         transcriptions that may be redistributed, with metadata
  mappings/       parties, regions, district composition
  corrections/    overlays
  build/          published JSON
  boundaries/     catalogue and source lock
test/  docs/
```

## Data ingestion

1. **Acquire**: a script downloads each official file to an ignored cache and records URL, date, size and SHA-256. Raw files are not committed; the extracted DPR 2024 data is (see DATA_LICENSE.md).
2. **Extract**: text layers with a positional PDF reader; scans need OCR or manual transcription. The output is a reviewed table with page locators.
3. **Reconcile**: rows, columns and carried totals must add (check `V09`) before a table is accepted.
4. **Normalise**: map labels to party, region and district IDs through reviewed tables.
5. **Validate and build**: as in [06-data-validation.md](06-data-validation.md).

For DPR 2024 the party-by-district annex is a scan with a partial text layer: six pages extract and one needs transcription (see [10-dpr-2024-reference.md](10-dpr-2024-reference.md)). Treat OCR and manual entry as normal, not exceptional.

Sirekap images, scraper output and quick counts are never inputs to published results.

## Build

Deterministic: sorted keys, fixed number formatting, no timestamps inside data files, pinned tool versions. Committed output must equal a fresh build from committed inputs. Where inputs cannot be committed, the lock file holds their hashes and CI verifies committed transcriptions instead.

## Frontend

Vanilla ES modules and SVG. Views: national, district, party, comparison and source notes. A hemicycle is a simple SVG layout and needs no library. Data loads progressively: index, election summary, then district detail.

## Geographic processing

Dissolve and topology-preserving simplification are needed. The standard library cannot do this safely. Candidates, to be tried in Phase 3 and chosen on evidence: Shapely plus a TopoJSON writer in Python, or mapshaper as a pinned build-time tool. Neither runs in the browser. Store WGS 84 longitude and latitude; project in the client.

## Dependencies

| Need | Recommendation |
|---|---|
| Browser | none |
| Data build | Python 3.12 standard library, plus the PDF reader below |
| History extraction | A standard-library HTML table reader over pinned Wikipedia revisions; no added dependency |
| Map geometry | `shapely` 2.2.0 (BSD-3-Clause), build time only, to merge regency polygons. The output is SVG paths on an integer grid, so the browser needs no mapping library |
| PDF text | `pypdfium2` 5.16.0 (BSD-3-Clause and Apache-2.0), pinned in `requirements.txt`, build time only. Text is rebuilt into table rows from its position. It replaced `pdftotext`, whose layout output split or clipped table cells and whose usable modes differ between Xpdf and Poppler |
| OCR | only if needed, with mandatory reconciliation |
| Geometry | one of the two options above, build-time only |
| Tests | `unittest`, `node --test`, Playwright |

## Testing and CI

Unit tests for rules and parsers; data reconciliation; join coverage; a browser smoke test of the staged site served under `/indonesia-elections/`. CI runs on pull requests. Deployment runs only from `main`, using the tested artefact. No workflow is added until there is something to test. A separate workflow (`rebuild.yml`) rebuilds the committed data from its pinned sources each week and fails if anything differs; it is not part of deployment, so an unreachable source cannot block a release.

## Performance and size

Targets to validate: initial load under 500 KB compressed; a district detail under 100 KB; no single file over 5 MB. GitHub documents a 1 GB limit for a published site, a recommended 1 GB for the source repository and a soft 100 GB monthly bandwidth limit (S170). Size estimates are in [05-data-schema.md](05-data-schema.md).

## Accessibility

Keyboard access to every district, a table equivalent for every chart and map, visible focus, contrast-checked colours with patterns or labels so party identity never depends on colour alone, respect for reduced-motion and colour-scheme preferences, and Indonesian terms marked with `lang="id"`.
