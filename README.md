# Euclidean tensor prices on grids and Boolean tables

**Haozun Huang** · [ORCID](https://orcid.org/0009-0001-3656-0400)

## Manuscripts

**[Paper A · Euclidean Tensor Prices on Planar Lattices — Adaptive Placements, Steiner Routing Trees, and Grid Border Circuits](paper_grid/main.pdf)**

[Zenodo v2.0.0](https://doi.org/10.5281/zenodo.25511020) · [38-page PDF](paper_grid/main.pdf) · [TeX](paper_grid/main.tex) · [Source ZIP](release/02-Grid-Prices-2.0.0-source.zip) · [Four verification suites](grid_checks/README.md)

The phase diagram on page 3 gives the critical list size $d^{2/3}$ among fixed powers. Theorem B allows cut-dependent placements. Theorems A and E give all-field border circuit bounds using common output sites, with logarithmic slab thickness sufficient for the optimal bounded-load order. Theorems C, D, F and G treat Steiner trees, the real-capacity threshold $8/3$, directed Hamiltonian cycle and non-Euclidean products.

[First edition](https://doi.org/10.5281/zenodo.25507740) · [Earlier proof audit](02_grid/review.md) · [Build report](release/build-report.json)

**[Paper B · Integral Orbits, Halfspace Depth, and Natural-Property Barriers for Euclidean Tensor Prices in NOF and Boolean Complexity](paper_nof/main.pdf)**

The paper studies support membership in number-on-forehead communication and Boolean complexity. Sections 3 and 4 give joint integral transformations fixing the constant tensor. Section 5 allows an independent transformation at each cut and obtains a density obstruction under the stated observation restrictions.

[Zenodo](https://doi.org/10.5281/zenodo.25507757) · [Standalone TeX](paper_nof/main.tex) · [Finite examples](01_nof/review.md) · [Exact certificates](01_nof/run.log)

## Lean 4

The [companion software](https://doi.org/10.5281/zenodo.25507766) preserves the formalization of the first edition. The [declaration guide](04_lean/README.md) maps all 27 supporting statements in the `PriceBarrier` namespace. Both target modules import only Init. Import `Solution` for reuse. The [comparison log](04_lean/run.log) records local evidence and the [preflight](04_lean/PALOMAR_PREFLIGHT.md) identifies the limitations. The full analytic, probabilistic and circuit arguments remain informal.

[Formalization metadata](04_lean/formalization.yaml) · [Comparator](04_lean/comparator.json) · [Lean citation](04_lean/CITATION.cff)


## Verification

Use Python 3.11 or later with PyYAML, PyMuPDF, NetworkX, NumPy and SymPy. Run the first command for the offline release checks, including the four Grid suites. The next two reproduce the earlier paper-specific checks.

~~~sh
python -B verify.py
python -B 02_grid/check.py
python -B 01_nof/check.py
~~~

The optional `python -B verify.py --replay` also runs the earlier Lean comparison and requires the [checker tools](04_lean/README.md). To rebuild the manuscript, extract the source ZIP in a separate folder and follow its README.

[Release and citation information](release/SUBMISSION_PACK.md) · [Earlier comparisons](audit/comparison.md)

## Authorship and license

Haozun Huang directed the work and assumes responsibility for the proofs, citations and software. OpenAI Codex assisted with derivations, writing, checks and formalization. The papers and manuscript sources use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The software uses [MIT](LICENSE).
