# Indonesia Election Atlas

An independent, politically neutral, open-source atlas of Indonesia's electoral history, to be published as a static website.

**Status: DPR 2024 in full; national results for 1955 to 2019, presidential elections and 2024 regional heads from a secondary source.** Site: https://quickstickk.github.io/indonesia-elections/

The atlas is not affiliated with the General Elections Commission (KPU) or any government body, party or candidate.

## What is planned

DPR, presidential, DPD, regional head and regional council elections, from 1955 onwards, with results traced to their sources, the electoral rules of each election, and district maps labelled by how they were built. The first release covers DPR 2024. Details are in the [project scope](docs/00-project-scope.md) and [roadmap](docs/08-development-roadmap.md).

## Running it locally

Needs Python 3.12. Use a virtual environment.

```
pip install -r requirements-dev.txt
python -m unittest discover -s test
python test/smoke.py
python -m scripts.build_dpr_2024
python -m scripts.build_map
python -m scripts.build_history
python -m scripts.assemble_site
python -m http.server -d _site
```

Then open http://localhost:8000/. The browser test uses synthetic data and an installed Edge (set `SMOKE_CHANNEL=chrome` for Chrome). The site shows national results, the seat chart, a map of the 84 districts, all 84 districts with the allocation steps and candidates, and a candidate search.

The build downloads three KPU files into `research-cache/`, which Git ignores, checks them against recorded hashes and writes results and a validation report to `data/dpr-2024/`. Five party blocks on two scanned pages have no text layer and are typed into `data/transcriptions/kpu-2024.json`.

## Data source and reuse

National results before DPR 2024, presidential results and 2024 regional heads come from Wikipedia and are licensed CC BY-SA 4.0 ([data/history](data/history/LICENSE.md)). The national and presidential figures have been compared with KPU documents (S172-S176): in 2 elections every compared item was found and matches, 9 are only partly checked and 8 differ, with both values shown (G055, G058). Thirteen elections before DPR 2024 also have a province map (G059); DPR and Konstituante 1955 and DPR 1971 to 1987 have maps from rounded vote shares typed from pemilu.asia (S177), unverified and without a reuse licence (G060, G061).

Figures and candidate names are taken from General Elections Commission (KPU) decisions and rearranged by this atlas. The KPU has not approved this use, and the MIT licence does not cover them. The map outlines are derived from geoBoundaries (CC BY 3.0 IGO) and are not official. See [DATA_LICENSE.md](DATA_LICENSE.md).

## Documentation

| Document | Content |
|---|---|
| [Project scope](docs/00-project-scope.md) | Aims, coverage and principles |
| [Electoral history](docs/01-electoral-history.md) | Election inventory and timeline |
| [Electoral system](docs/02-electoral-system.md) | Rules by election and what they mean for the data |
| [Data sources](docs/03-data-sources.md) | Source assessment and coverage |
| [Electoral boundaries](docs/04-electoral-boundaries.md) | District definitions and map availability |
| [Data schema](docs/05-data-schema.md) | Proposed data model with synthetic examples |
| [Data validation](docs/06-data-validation.md) | Proposed checks |
| [Technical architecture](docs/07-technical-architecture.md) | Recommended design and comparison with the Malaysian atlas |
| [Development roadmap](docs/08-development-roadmap.md) | Phases and first release |
| [Research gaps](docs/09-research-gaps.md) | What is not yet known |
| [DPR 2024 reference](docs/10-dpr-2024-reference.md) | Verified figures for the first election |
| [KPU reuse request](docs/11-kpu-reuse-request.md) | Draft permission request, not sent |
| [Source register](docs/SOURCES.md) | Every cited source |

Much of the history before 2024 still rests on secondary sources. Check the status column and the gap register before relying on a figure.

## Related project

The design draws on [Malaysia Election Atlas](https://github.com/QuickStickk/malaysia-elections). The two are independent; this project has no runtime dependency on it, and Indonesia's multi-member proportional elections need a different data model.

## Licence

Code and original documentation are under the [MIT licence](LICENSE). Third-party data, documents and maps keep their own terms; see [DATA_LICENSE.md](DATA_LICENSE.md).
