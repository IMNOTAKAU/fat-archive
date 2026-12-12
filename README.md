# Fat Archive

[Browse the evidence](CATALOG.md) · [Next tests](CATALOG.md#next-tests) · [Completed tests](CATALOG.md#completed-tests) · [Fat Atlas](https://imnotakau.github.io/fat-atlas/)

An open history of biological tests and what to investigate next. The first collection covers **nuclear size, growth and cell-cycle timing**. It links individual figure panels, model arguments and checked decisions. Each entry names the measured quantity, study population, source, outcome and limit on interpretation.

## What changed because of this archive?

[Viana et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9834050/#Fig13) reported that nuclear surface area explained a distinctive share of variation in speckle volume. [Fat's scaling analysis](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=speckles) found that a surface-like power of cell volume beat a proportional rule. Neither comparison answered whether measuring the nuclear surface was worth the trouble on a new imaging plate.

We [locked a test](https://github.com/IMNOTAKAU/fat-archive/blob/39b1e80397566d26a0b9f35fe1235957b3f3f001/plans/speckles.md) and [ran it in Fat Labs](https://github.com/IMNOTAKAU/fat-labs/tree/ef9c422/studies/speckles). Across 2,837 cells, nuclear surface area beat both fixed volume rules on all six held-out plates. Mean squared log error was 37.35% lower than the cell-volume proxy. [FAT-000009](https://imnotakau.github.io/fat-atlas/?id=FAT-000009) records the comparison. The same data underlie all three analyses. The next question is whether the advantage survives independent segmentation and a different cell line.

## What is in the first collection?

| Entries | Evidence |
| ---: | --- |
| 13 | Reported comparisons from figures and results text |
| 2 | Arguments from models, kept separate from observations |
| 56 | Individual checks on pinned Fat reports |
| 13 | Logical combinations of checks |

These 84 entries come from six selected papers and five [Atlas reports](data/atlas.json). Counts of entries are **not counts of independent experiments**. A cohort identifier groups related material conservatively. Different identifiers alone do not guarantee independence. The coverage is selective. Unpublished and inaccessible work can be missing.

The [first literature search](data/screening.json) returned 75 Europe PMC hits for one narrow query. After identifier filtering, 74 candidates remained outside the evidence collection. The six seed papers were chosen by hand. The search is a separate channel for finding more work. No search hit is automatically evidence.

## Search locally

Python 3.11+ with SQLite FTS5 is sufficient. The first command builds a local index on demand. All commands in this block work offline.

```sh
python archive.py search "growth duration"
python archive.py trace dixon-pooled
python archive.py search --outcome inconclusive
python archive.py search --diagnostic insufficient-history
python archive.py trace FAT-000009/proxy-both
python archive.py next --ready
python archive.py search --through 2024 --json
python archive.py backtest
```

A trace includes evidence that qualifies the chosen result and all directly linked tests. For example, the [pooled growth-rate correlation](https://pmc.ncbi.nlm.nih.gov/articles/PMC12221235/#F6) changed interpretation after the authors accounted for colony time. Other records distinguish missing observations, inadequate measurement resolution, too few complete lineages and wide uncertainty intervals. A missed decision rule alone never supplies a biological cause.

The year cutoff filters publication years and suppresses links to later entries. The annotations were written with hindsight. The backtest replays a real locked forecast on a third movie from its stored aggregate outcomes. It is neither blind historical discovery nor a new raw-data replay.

## Where to look next

`python archive.py next` prints each proposed question, cited tests, what remains unresolved, required observations, discriminating comparison and interpretation. Proposals with available data appear first. Ordering within groups is editorial. Reusing the same source never buys extra priority. The suggestions are curated and open to challenge.

## Find and review more tests

```sh
python sources.py discover --limit 100
python sources.py inspect --pmc PMC12221235
python sources.py inspect --pmc PMC12221235 --paragraph 25
python sources.py verify
python sources.py cached
python archive.py check
python -m unittest
```

Discovery reads one page of [Europe PMC](https://europepmc.org/RestfulWebService) results, with optional `--query`. Inspection extracts captions and numbered paragraphs for local review. Full text stays in ignored storage. Online verification checks all pinned paper bytes, figure and paragraph anchors and Atlas records and reports. Cached verification rechecks the six local article objects. A source change requires review. Hashes verify identity. They cannot certify an interpretation.

See [the review guide](CONTRIBUTING.md) for evidence rules and the path from a proposed test to an outcome.

## Storage and reuse

- Git versions the curated JSON, [connections](data/connections.json), [open questions](data/questions.json), [completed tests](data/completed.json) and source pins. `cache/` stores fetched objects by SHA-256. No raw microscopy or full articles are shipped.
- `python archive.py export` writes JSON Lines under `build/export/`. Install PyArrow and add `--parquet` for Zstandard-compressed tables. Use `build/archive.sqlite` directly for local queries.
- For a shared mirror, install `psycopg[binary]`, point `FAT_ARCHIVE_DSN` at a PostgreSQL database you administer and run `python mirror.py`. Each version has a fingerprint. Loading the same version twice preserves row counts. CI checks this in PostgreSQL 16.
- [Fat](https://github.com/IMNOTAKAU/fat) has no Archive dependency. Raw analyses live in [Fat Labs](https://github.com/IMNOTAKAU/fat-labs). Lean checks decision logic in Atlas. Paper summaries here are interpretations, including where the authors reported a null result.

## Attribution

[Apache 2.0](LICENSE) covers original code and prose. Publications, source metadata and derived measurements retain their source terms. See the [paper register](data/papers.json) and the linked study READMEs for attribution. The Allen Institute for Cell Science measurements come from [Viana et al.](https://doi.org/10.1038/s41586-022-05563-7) and [Dixon et al.](https://doi.org/10.1016/j.cels.2025.101265) under the [Allen research and noncommercial terms](https://www.allencell.org/terms-of-use.html). The RPE1 measurements derive from [Leger et al.](https://doi.org/10.5281/zenodo.14774038) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
