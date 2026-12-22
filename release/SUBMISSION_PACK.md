# Paper A v2.1.0 · Release and citation information

Haozun Huang · [ORCID 0009-0001-3656-0400](https://orcid.org/0009-0001-3656-0400) · [GitHub](https://github.com/u5n/euclidean-tensor-prices) · [Zenodo 10.5281/zenodo.25536683](https://doi.org/10.5281/zenodo.25536683)

## Euclidean Tensor Prices on Planar Lattices — Adaptive Placements, Steiner Routing Trees, and Grid Border Circuits

[32-page PDF](01-Grid-Prices-2.1.0.pdf) · [Single-file source](03-Grid-Prices-2.1.0.tex) · [Source and checks](02-Grid-Prices-2.1.0-source.zip) · [Checksums](SHA256SUMS) · [Bibliography review](REFERENCES.md)

**Classification** · cs.CC, math.CO · MSC 2020 68Q17, 05C40, 05D40, 52A40

**Keywords** · Euclidean tensor prices, planar lattices, adaptive placements, Steiner routing trees, grid border circuits, discrepancy, Green functions, Hamiltonian cycle

**Licenses** · CC BY 4.0 for the manuscript and TeX source · MIT for software

### Abstract

For the square-grid state sums of OpenAI’s “Paths, trees and grids separate Valiant’s hierarchy”, we study two-hub Euclidean tensor prices with a choice of terminal placements. On d vertices with w bits per edge, a list of size ⌊d^a⌋ changes the optimal bridge budget at a = 2/3. Both the uniform and direct-sum tests attain Θ(w^(3/2)) there and Θ(w^(2/(2−a))) for 2/3 < a < 1. Their logarithmic crossover scales differ. Any fixed weighted supplier tree with free Steiner sites preserves the single-placement orders. For capacities in [1/2, 2] the least fixed bridge cost guaranteeing our small-saving count uniformly for 1/ln r ≤ p ≤ 1/16 on the r-square is 8/3. A slab of logarithmic thickness attains the bounded-load optimum for the direct sum. The resulting border circuit lower bound on cubic grids is exp(Ω((ln n)^(3/2)/(ln ln n)^(1/4))) over every field. We also project directed Hamiltonian cycle of order a from a binary grid of side O(a log a) with unit multiplicities and bound savings in products of real trees and Hadamard manifolds.

### Citation and version history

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

Theorem C optimizes over sides admitting a balanced labeled partition. Theorem D makes necessity uniform over capacity assignments and placements. The finite example in Theorem G uses two suppliers, one unit-weight link and the original balance interval. The printed 144-entry flow certificate is on page 24.

Use [the first edition](https://doi.org/10.5281/zenodo.25507740) and [the preceding edition](https://doi.org/10.5281/zenodo.25511020) for historical comparisons. The [concept DOI](https://doi.org/10.5281/zenodo.25507739) covers all versions.

### Relation to OpenAI problem 379

For oai-math-revised, Theorems A and E strengthen the common-site comparison. Theorem B optimizes a geometric test with cut-dependent sites. Theorem F uses an independent projection. Page 5 lists inputs and credits earlier overlapping work. The [comparison](../audit/comparison.md) documents the baseline.

### Hexagon disclosure

OpenAI Codex generated the manuscript and technical derivations. Haozun Huang understood the broad research direction and chose which questions to pursue. Multiple AI agents reviewed the arguments, and four Python suites checked selected finite cases. Huang did not personally verify the technical mathematical derivations. He takes responsibility for the submission.

## B · NOF communication and Boolean complexity

**Title** — Integral Orbits, Halfspace Depth, and Natural-Property Barriers for Euclidean Tensor Prices in NOF and Boolean Complexity

**Files** — [Manuscript, 22 pages](../paper_nof/main.pdf) · [Self-contained TeX](../paper_nof/main.tex) · [Exact checks](../01_nof/check.py) · [Recorded results](../01_nof/run.log)

**Subjects** — cs.CC, math.CO. **Keywords** — number-on-forehead communication, tensor invariants, integral orbits, halfspace depth, MDS codes, monotone complexity, natural proofs, parity circuits.

### Abstract

Information-set tensors can attain a universal Euclidean price bound while their support membership has a two-bit number-on-forehead protocol. We characterize equality of two geometric bounds by halfspace depth. We construct integral changes of basis preserving the constant tensor and all affine encodings over every field. A two-bit table shares its orbit with a table restricting to any prescribed core. The maximum local alphabet size three is sharp for this joint-orbit separation. One monotone formula with $2m+1$ gates shares its orbit with a family containing every function of $2m$ bits on a control slice. Finally, a single nonuniform depth-four polynomial-size parity circuit agrees with almost every truth table on the tuple of augmented integral row orbits for every smaller side of at most $N/2-\tfrac12\log_2 N-O(1)$ bits. A property of this tuple excluding that circuit has doubly exponentially small density. Each complementary side stays at one site and may use a separate change of basis.

## C · Companion formalization

**Title** — Integral Boolean orbit maps and finite two-hub inequalities in Lean 4

**Files** — [v0.4 metadata](../04_lean/formalization.yaml) · [Declaration guide](../04_lean/README.md) · [Comparator](../04_lean/comparator.json) · [Evidence](../04_lean/run.log) · [Palomar preflight](../04_lean/PALOMAR_PREFLIGHT.md) · [Software citation](../04_lean/CITATION.cff)

**Subjects** — cs.CC and math.CO, MSC 68Q17 and 05C40. **Keywords** — Lean 4, certified mathematics, integral linear maps, partial coloring, zero-sum partitions, tensor prices. **Software version** — 0.1.0 as in the Lake configuration. **License** — MIT.

### Scope

We formalize 27 supporting results in Lean 4 using only Init. Rectangle fibers characterize two-view tests and visible overlap gives a recognition criterion. Integral tag maps and first-leg shears preserve affine encodings and have explicit inverses. Private columns recover the coefficients in an augmented row relation. On the geometric side we prove boundary rigidity, finite weighted split inequalities, a bounded zero-sum partition for labeled integer charges, fixed-cardinality moment identities, a rounding count and scalar inequalities for the two-hub objective. The analytic signing estimates, probabilistic existence arguments and circuit lower bounds remain outside the formalization.
