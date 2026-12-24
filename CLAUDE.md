# Indonesia Election Atlas: engineering guidance

Canonical instructions for coding agents. `AGENTS.md` points here.

## Purpose

An independent, politically neutral, static atlas of Indonesia's electoral history. MIT code; data licensed source by source. Intended host: GitHub Pages under `/indonesia-elections/`.

Current stage: DPR 2024 in full, plus national, presidential and 2024 regional head results from a secondary source (G055). The site is deployed to GitHub Pages from `main` by `.github/workflows/pages.yml`. Do not describe anything as working until it is, and do not list commands here before they exist.

## Before working

- Read [docs/00-project-scope.md](docs/00-project-scope.md) and the document for the area you are changing.
- Check [docs/09-research-gaps.md](docs/09-research-gaps.md). Do not build on a point that is listed as open as though it were settled.
- Check `git status` and the branch. Preserve uncommitted work.

## Engineering principles

- Vanilla HTML, CSS, SVG and ES modules; Python 3, standard library first; static JSON; no backend, database, paid API or visitor key.
- Add a dependency, framework or build tool only with a demonstrated need, recorded in [docs/07-technical-architecture.md](docs/07-technical-architecture.md).
- Builds are deterministic. Runs on Windows (PowerShell) and Linux. UTF-8 everywhere; LF line endings.
- Keep Indonesian electoral logic separate from generic rendering and interface code.
- [Malaysia Election Atlas](https://github.com/QuickStickk/malaysia-elections) is a reference only. No runtime dependency; never modify it or the Singapore atlas.

## Data integrity

- Preserve source values. Corrections are separate overlays with evidence, original value, replacement, reason and scope, guarded so they fail if the original changes.
- Never infer a missing winner, vote, boundary or statistic.
- `0`, unknown, unavailable and not applicable are distinct. Unknown is `null`, never `0`.
- Votes and seats are integers. Calculated values live in separate fields from sourced values.
- Never combine figures from different counting stages or incompatible sources into one total.
- Never relax a validation rule to hide a discrepancy. See [docs/06-data-validation.md](docs/06-data-validation.md).

## Electoral system invariants

Details and citations: [docs/02-electoral-system.md](docs/02-electoral-system.md).

- A district returns many seats. Never count seats by counting district records.
- Keep party-only votes, candidate votes and party totals separate; count each vote once.
- Seats go to parties first, then to candidates. A candidate with more votes than an elected candidate elsewhere can lose.
- Allocation methods and thresholds are versioned by election. Recomputation **checks** official results; it never replaces them.
- The DPR threshold does not remove a party from DPRD allocation.
- Store raw allocation, official determination, inducted members and PAW replacements as separate dated records.
- Every rule has an effective election range. Never apply current law to a past election.
- Indirect selections by an assembly are never presented as popular votes.
- New Order results carry their context and appointed seats, and are not presented as comparable with competitive elections.
- A draft bill or proposal is never described as law.

## Boundaries

- Every geometry has a vintage, authority, licence and derivation class (A to E). See [docs/04-electoral-boundaries.md](docs/04-electoral-boundaries.md).
- Never draw a past election on current boundaries without checking for region splits (*pemekaran*) and documenting the method.
- Identical names do not imply identical areas. No silent fuzzy matching; use reviewed mapping tables. Keep BPS and Kemendagri codes separately.
- Derived geometry is labelled derived. Unmatched results and overseas votes stay visible in tables and totals.

## Licensing and privacy

- Public access is not a licence. Check [DATA_LICENSE.md](DATA_LICENSE.md) before committing any third-party file; if redistribution is unresolved, do not commit it.
- Do not use GADM in anything published.
- Never collect or publish identity numbers (NIK), addresses, contacts, dates of birth, religion or ethnicity. Document the electoral purpose of every candidate field.
- Respect site terms and rate limits; never bypass access controls.

## Sources and uncertainty

- Every source gets an `Snnn` ID in [docs/SOURCES.md](docs/SOURCES.md); documents cite IDs.
- Keep statuses distinct: discovered, metadata inspected, contents inspected, independently reconciled, suitable for redistribution. A search excerpt is only "discovered".
- Prefer official and legal texts. Say when a text was read only as a third-party transcription.
- When unsure, mark the statement unverified and add or update a `Gnnn` gap. When sources disagree, record both and say why one is preferred.
- Do not invent URLs, identifiers, article numbers, licence terms or figures.

## Writing

British English; keep official Indonesian terms with a short gloss at first use. Neutral tone, no endorsement or loaded language, no emojis, no marketing language. Take particular care with 1965-66, the New Order, East Timor, Aceh, Papua, religion and ethnicity: sourced, election-relevant facts only.

## Testing

```
pip install -r requirements-dev.txt     # in a virtual environment
python -m unittest discover -s test     # unit tests, synthetic inputs, no network
python -m scripts.build_dpr_2024        # downloads locked KPU files, builds into data/dpr-2024/
python test/smoke.py                    # browser test, synthetic data; needs Edge (SMOKE_CHANNEL=chrome for Chrome)
python -m scripts.build_map             # downloads the locked boundary file, writes data/dpr-2024/map.json
python -m scripts.build_history         # pinned Wikipedia revisions, writes data/history/ (CC BY-SA 4.0)
python -m scripts.assemble_site         # stages site and committed data into _site/
python -m http.server -d _site          # preview at http://localhost:8000/
```

Scanned pages are typed into `data/transcriptions/kpu-2024.json`. The owner decided on 24 December 2026 to publish DPR 2024 figures and candidate names without written KPU permission (G040, [DATA_LICENSE.md](DATA_LICENSE.md)); that decision covers no other source or dataset. The comparison figures in `data/official/` were published later by a choice the owner delegated (see DATA_LICENSE.md). KPU files themselves are not committed. Add tests with new code. There are no JavaScript unit tests: keep calculations in Python and the browser code to presentation. `_site/` is build output; do not commit it. Do not claim a check passed unless it was run. Do not add empty suites, placeholder workflows or badges.

## Git

- Work on a topic branch, never directly on `main`. Conventional commit messages, one logical change each.
- Never force push or rewrite history.
- Push, pull request, merge and deployment each need the owner's explicit instruction.

## Keeping documents current

Update the relevant `docs/` file, the gap register, the source register and the README status line in the same change as the work they describe. Close a gap only with the evidence that closes it; keep its ID. Do not start the next roadmap phase without the owner's go-ahead.
