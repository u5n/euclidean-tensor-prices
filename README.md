# Euclidean tensor prices on grids and Boolean tables

**[Haozun Huang](https://orcid.org/0009-0001-3656-0400)** · Paper A v2.1.0 · [Zenodo 10.5281/zenodo.25536683](https://doi.org/10.5281/zenodo.25536683) · [32-page PDF](paper_grid/main.pdf) · [TeX](paper_grid/main.tex) · [Source ZIP](release/02-Grid-Prices-2.1.0-source.zip)

## Paper A · Euclidean Tensor Prices on Planar Lattices — Adaptive Placements, Steiner Routing Trees, and Grid Border Circuits

| Theorem | Hypotheses | Conclusion | Supporting checks |
|---|---|---|---|
| [A · p. 2](paper_grid/main.pdf#page=2) | Unit square grid, common sites | Sharp single-placement budgets and an all-field border bound | [Shell identities](04_lean/Solution.lean) |
| [B · p. 3](paper_grid/main.pdf#page=3) | Unit square, list fixed before the cut | Critical exponent 2/3 for the geometric tests, with separate crossover scales | [Lists](grid_checks/lists_trees.py) |
| [C · p. 3](paper_grid/main.pdf#page=3) | One placement, fixed weighted supplier tree, admissible side | Single-placement orders persist with free Steiner sites | [Trees](grid_checks/lists_trees.py) |
| [D · p. 4](paper_grid/main.pdf#page=4) | All loads per edge in [1/2, 2], 1/ln r ≤ p ≤ 1/16 | Least fixed cost 8/3 for the uniform small-saving count | [Flow](grid_checks/real_capacity.py) |
| [E · p. 4](paper_grid/main.pdf#page=4) | Unit slabs, common sites for circuit transfer | Logarithmic thickness attains the direct-sum optimum | [Slabs](grid_checks/slabs_and_metrics.py) |
| [F · p. 4](paper_grid/main.pdf#page=4) | Directed cycle polynomial of order a ≥ 2 | Binary grid projection of side O(a log a), multiplicity one | [Projection](grid_checks/slabs_and_metrics.py) |
| [G · p. 5](paper_grid/main.pdf#page=5) | Bounded degree, linear edge count, stated product metrics | Dimension-independent bounds for fixed supplier trees | [Metrics](grid_checks/slabs_and_metrics.py) |

~~~bibtex
@misc{Huang2026GridPrices,
  author = {Huang, Haozun},
  title = {{Euclidean Tensor Prices on Planar Lattices} ---
           Adaptive Placements, Steiner Routing Trees, and Grid Border Circuits},
  year = {2026},
  publisher = {Zenodo},
  version = {2.1.0},
  doi = {10.5281/zenodo.25536683},
  url = {https://doi.org/10.5281/zenodo.25536683}
}
~~~

<details>
<summary>Abstract and version history</summary>

For the square-grid state sums of OpenAI’s “Paths, trees and grids separate Valiant’s hierarchy”, we study two-hub Euclidean tensor prices with a choice of terminal placements. On d vertices with w bits per edge, a list of size ⌊d^a⌋ changes the optimal bridge budget at a = 2/3. Both the uniform and direct-sum tests attain Θ(w^(3/2)) there and Θ(w^(2/(2−a))) for 2/3 < a < 1. Their logarithmic crossover scales differ. Any fixed weighted supplier tree with free Steiner sites preserves the single-placement orders. For capacities in [1/2, 2] the least fixed bridge cost guaranteeing our small-saving count uniformly for 1/ln r ≤ p ≤ 1/16 on the r-square is 8/3. A slab of logarithmic thickness attains the bounded-load optimum for the direct sum. The resulting border circuit lower bound on cubic grids is exp(Ω((ln n)^(3/2)/(ln ln n)^(1/4))) over every field. We also project directed Hamiltonian cycle of order a from a binary grid of side O(a log a) with unit multiplicities and bound savings in products of real trees and Hadamard manifolds.

[First edition](https://doi.org/10.5281/zenodo.25507740) · [2.0.0](https://doi.org/10.5281/zenodo.25511020) · [Changes and checks](release/ACCEPTANCE.md) · [References](release/REFERENCES.md) · [Build report](release/build-report.json)

</details>

**[Paper B · Integral Orbits, Halfspace Depth, and Natural-Property Barriers for Euclidean Tensor Prices in NOF and Boolean Complexity](paper_nof/main.pdf)**

The paper studies support membership in number-on-forehead communication and Boolean complexity. Sections 3 and 4 give joint integral transformations fixing the constant tensor. Section 5 allows an independent transformation at each cut and obtains a density obstruction under the stated observation restrictions.

[Zenodo](https://doi.org/10.5281/zenodo.25507757) · [Standalone TeX](paper_nof/main.tex) · [Finite examples](01_nof/review.md) · [Exact certificates](01_nof/run.log)

## Lean 4

The [companion software](https://doi.org/10.5281/zenodo.25507766) preserves the formalization of the first edition. The [declaration guide](04_lean/README.md) maps all 27 supporting statements in the `PriceBarrier` namespace. Both target modules import only Init. Import `Solution` for reuse. The [comparison log](04_lean/run.log) records local evidence and the [preflight](04_lean/PALOMAR_PREFLIGHT.md) identifies the limitations. The full analytic, probabilistic and circuit arguments remain informal.

[Formalization metadata](04_lean/formalization.yaml) · [Comparator](04_lean/comparator.json) · [Lean citation](04_lean/CITATION.cff)


## Verification

Use Python 3.11 or later with PyYAML, PyMuPDF, NetworkX, NumPy and SymPy. Run the first command for the offline release checks, including the four Grid suites. The next two reproduce the earlier paper-specific checks.

~~~sh
python -X utf8 -B verify.py --require-zip
python -B 02_grid/check.py
python -B 01_nof/check.py
~~~

The optional `python -B verify.py --replay` also runs the earlier Lean comparison and requires the [checker tools](04_lean/README.md). To rebuild the manuscript, extract the source ZIP in a separate folder and follow its README.

[Release and citation information](release/SUBMISSION_PACK.md) · [Earlier comparisons](audit/comparison.md)

## Paper A authorship and licenses

OpenAI Codex generated the manuscript and technical derivations. Haozun Huang understood the broad research direction and chose which questions to pursue. Multiple AI agents reviewed the arguments, and four Python suites checked selected finite cases. Huang did not personally verify the technical mathematical derivations. He takes responsibility for the submission.

The preprints and their TeX sources use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The software uses [MIT](LICENSE). The [release checksums](release/SHA256SUMS) cover the PDF, standalone source, ZIP and metadata.
