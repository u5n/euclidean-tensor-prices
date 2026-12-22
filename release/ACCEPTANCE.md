# Paper A · Changes and verification for 2.1.0

The 32-page [paper](../paper_grid/main.pdf) replaces a 38-page layout, a reduction of 15.79%. The text retains all seven theorems and the full flow certificate. Ten-point Latin Modern, modestly wider text and grouped statements account for most of the page reduction. Added proof explanations bring the whitespace-delimited TeX count from 18,371 to 18,706.

## Statements to cite

| Statement | Reading in this edition | Reason |
|---|---|---|
| B · p. 3 | The sublinear count is for every list of size at most ⌊d^a⌋ and every eligible p. | The logarithmic window immediately before it uses a different cap. |
| C · p. 3 | Optimize only over grids with at least one balanced labeled partition. | With k = 5 and d = 4, every class would have to be nonempty. Even at k = 7 and d = 9 every class has size at most one. Both empty tests pass at arbitrary cost. For d ≥ 2k the floor and ceiling class sizes suffice. |
| D · p. 4 | The necessity statement is uniform over capacities and placements. | Unit capacities satisfy the common-denominator condition even at zero cost. The fixed threshold 8/3 concerns 1/ln r ≤ p ≤ 1/16. |
| E · p. 4 | The range and incident-load bound are fixed. The graph has at least two vertices and an edge. | These conventions keep the objective and its normalization defined. |
| G · p. 5 | The finite metric example uses two suppliers, one unit-weight edge and the original one-third balance window. | A weight of seven would exceed a straight cut’s saving at h = r/6. A finite tree may lack infinite rays, so the median argument now uses short geodesics. |

## Proof guide

The notation table is on page 2. The version note, external inputs and proof architecture are on page 5. Sections 2.3, 3.3 and 5 connect the weighted mixed term to curvature, the covariance cutoff to the entropy budget, and the coupled path to the extremal flow. The first-variation and spectral arguments now distinguish the incident load from total mass and explicitly place all hubs in the common terminal hull.

The two decimal coefficients in the estimates are exact fractions, 3/2 and 7/50. The entropy margins are 115γ and 3γ. For r ≥ 512 the unscaled perturbation on the central square is at most 32/r + 6/r² before multiplication by d/(d−1). All 144 signed entries remain printed, and the divergence of the correction is stated separately. The other decimal tokens in the TeX are layout parameters, identifiers or reference numbers.

The old scope paragraph and repeated introductory comparisons have been consolidated. No unfinished proof branch or generic disclaimer matched the preceding edition, so none was deleted. The [source review](REFERENCES.md) covers 15 entries and 16 links.

## Reproduction

The [build report](build-report.json) records the three-pass pdfLaTeX build with shell escape disabled, embedded fonts and zero final diagnostics. All 32 pages were rendered for review. Each theorem anchor was compared to its printed start. The three representations of the flow agree, in the PDF on page 24, in TeX and in Python.

Run `python -X utf8 -B verify.py --require-zip` at the repository root. The four Python suites check selected finite cases. The three Lean sources and recorded checker output are compared by hash. No Lean tool was launched for this revision. Paper B and the earlier source packages remain unchanged.

## Responsibility

OpenAI Codex generated the manuscript and technical derivations. Haozun Huang understood the broad research direction and chose which questions to pursue. Multiple AI agents reviewed the arguments, and four Python suites checked selected finite cases. Huang did not personally verify the technical mathematical derivations. He takes responsibility for the submission.
