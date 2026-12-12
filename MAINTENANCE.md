# How this list is maintained

[Catalog](README.md#papers) · [Update log](CHANGELOG.md) · [Suggest an entry](CONTRIBUTING.md)

## Selection

Choose papers that explain a solution concept, introduce a distinct method, provide a reusable benchmark, or illustrate a substantive application. At least one level must have multiple objectives and a lower optimum or efficient response must constrain the upper decision. For optimization over a fixed Pareto set, the efficient set itself is the lower constraint. Include surveys covering these formulations.

Exclude ordinary single-level multiobjective learning, scalar problems at both levels and architectures described as two-stage without an optimization response. A multiobjective solver used only as a device to solve an otherwise scalar bilevel problem is outside scope.

## Friday review

Every Friday at 10:00 Asia/Shanghai, the maintainer’s local Codex task checks for new work and status changes. GitHub Actions checks the catalog on pushes and pull requests. It does not run the literature search.

1. Read the current default branch and the last dated update. Search from at least 30 days before that date through today. Revisit six months of late-indexed publications and older records missing a venue or official release.
2. Search arXiv, Crossref, publisher records, PMLR, NeurIPS, ICLR, AAAI, OpenReview, IEEE, ACM and Springer proceedings. Include EMO, CEC, GECCO, PPSN, TEVC, optimization and operations research journals. Follow citations and author links.
3. Combine `bilevel`, `bi-level` with `multiobjective`, `multi-objective`, `biobjective`, `many-objective`, `vector optimization` in both orders. Check British spelling, semivectorial, Pareto-constrained optimization, optimization over the (weakly) Pareto set, BLMOO, BLMOP, MOBLO, MOBL, 双层多目标优化 and 多目标双层规划.
4. Read the formulation. Record the leader first. Distinguish lower optimality from stationarity, exact efficiency from weak efficiency, and multiple minimizers from multiple objectives.
5. Verify the title, authors, year and venue against the publisher, proceedings or official acceptance list. A submission or a public review alone cannot establish acceptance. Merge DOI, arXiv ID and normalized title matches. Check authors and renamed papers by hand. Keep a stable `id` when a preprint acquires a venue, move its arXiv URL to `preprint` and replace `paper` with the official record.
6. Look for an implementation in the paper or on the authors’ public pages. Inspect the files. Record the scope of partial releases. Check new links and revisit older ones in rotation. A blocked request is inconclusive.
7. Update the latest reading suggestions and the dated Chinese notes only for substantive changes. Regenerate the tables and review the diff. Avoid empty weekly commits, preserve concurrent edits and verify the new revision on GitHub.

## Editing the source

Each UTF-8 row in [papers.csv](papers.csv) describes one work. Use a short stable lowercase ID, semicolon-separated authors and one original sentence on the contribution. Use the conference or issue year, or online year if there is no issue yet. Label online-first work where relevant.

| Field | Values |
|:---|:---|
| track | gradients, responses, evolution, theory, benchmarks, applications |
| level | MS, SM, MM, SM/MM, All |
| status | published, accepted, preprint |
| resource | Code, Community, Benchmark, Repository, Project, Announced, On request, or empty |
| url | Public evidence for the resource label. Leave blank with an empty resource. |
| paper / preprint | Primary record / optional earlier version. Use the arXiv abstract as the primary record for standalone preprints. |

**Code** requires author-linked implementation files. **Community** covers third-party or unconfirmed provenance. **Benchmark** covers data and reference fronts. **Repository** indicates an incomplete release. **Project**, **Announced** and **On request** require a supporting public link. None of these labels certifies reproducibility.

Run from the repository root with Python 3.9 or later. The checks use only the standard library.

```bash
python3 scripts/catalog.py
python3 scripts/catalog.py --check
python3 examples/response_filter.py
git diff --check
```

Only the stats and catalog blocks of the README are generated. The checks cover exact duplicate identifiers, normalized titles and links, metadata, local anchors, generated content and the example. Publication, code provenance and external link verification remain part of the Friday review.
