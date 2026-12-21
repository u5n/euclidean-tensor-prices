# Euclidean tensor prices on grids and Boolean tables

**Haozun Huang** · [ORCID](https://orcid.org/0009-0001-3656-0400)

## Manuscripts

**[Paper A · Sharp Two-Hub Euclidean Tensor-Price Ceilings on Planar Lattices](paper_grid/main.pdf)**  
*Adaptive Placement Lists, Zero-Cost Commensurability, and Grid Circuit Lower Bounds*

The grid comparison separates a uniform selector charge from a direct sum of individual cut prices. Section 8 treats lists of independent placements. Section 9 distinguishes a direct all-field circuit bound from a projection using a separate Hamiltonian-cycle theorem.

[Standalone TeX](paper_grid/main.tex) · [Proof audit](02_grid/review.md) · [Exact certificates](02_grid/run.log)

**[Paper B · Integral Orbits, Halfspace Depth, and Natural-Property Barriers for Euclidean Tensor Prices in NOF and Boolean Complexity](paper_nof/main.pdf)**

The paper studies support membership in number-on-forehead communication and Boolean complexity. Sections 3 and 4 give joint integral transformations fixing the constant tensor. Section 5 allows an independent transformation at each cut and obtains a density obstruction under the stated observation restrictions.

[Standalone TeX](paper_nof/main.tex) · [Finite examples](01_nof/review.md) · [Exact certificates](01_nof/run.log)

## Lean 4

The [declaration guide](04_lean/README.md) maps all 27 supporting statements in the `PriceBarrier` namespace. Both target modules import only Init. Import `Solution` for reuse. The [comparison log](04_lean/run.log) records local evidence and the [preflight](04_lean/PALOMAR_PREFLIGHT.md) identifies the limitations. The full analytic, probabilistic and circuit arguments remain informal.

[Formalization metadata](04_lean/formalization.yaml) · [Comparator](04_lean/comparator.json) · [Lean citation](04_lean/CITATION.cff)

## Reproduction

Run the following commands from the repository root with Python 3.11 or newer, PyYAML and PyMuPDF. The first runs offline without launching Lean. The second and third replay the arithmetic checks independently.

~~~sh
python -B verify.py
python -B 02_grid/check.py
python -B 01_nof/check.py
~~~

An optional `python -B verify.py --replay` additionally rebuilds and compares Lean exports. It needs the toolchain and checker binaries described in [04_lean](04_lean/README.md). Both manuscripts compile independently with pdfLaTeX or Tectonic. Use a separate build directory to preserve the checksummed copies.

The [source comparison](audit/comparison.md) and [follow-up](audit/review.md) describe the scope and limits of the catalog snapshots. See [release information](release/SUBMISSION_PACK.md) for citations and related work. These are preprints. The repository makes no claim to resolve P versus NP or to establish priority.

## Authorship and license

Haozun Huang led problem design and assumes responsibility for the work. OpenAI Codex assisted with derivations, writing, exact checks and Lean proofs. See the AI disclosures in both manuscripts and the structured production account in the Lean metadata.

[MIT license](LICENSE) · [Citation metadata](CITATION.cff)
