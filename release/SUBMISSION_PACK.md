# Citation and release information

Haozun Huang · [ORCID 0009-0001-3656-0400](https://orcid.org/0009-0001-3656-0400) · [GitHub](https://github.com/u5n/euclidean-tensor-prices) · [MIT](../LICENSE)

The manuscripts are independent preprints. The companion Lean software formalizes selected supporting lemmas.

## A · Euclidean Tensor Prices on Planar Lattices — Adaptive Placements, Steiner Routing Trees, and Grid Border Circuits

Haozun Huang (2026). Version 2.0.0. [Zenodo 10.5281/zenodo.25511020](https://doi.org/10.5281/zenodo.25511020) · CC BY 4.0, with the accompanying code under MIT.

[38-page PDF](../paper_grid/main.pdf) · [Standalone TeX](../paper_grid/main.tex) · [Source archive](02-Grid-Prices-2.0.0-source.zip) · [Computational checks](../grid_checks/README.md)

**Subjects** · cs.CC, math.CO · MSC 68Q17, 05C40, 05D40, 52A40

**Keywords** · Euclidean tensor prices, planar lattices, adaptive placements, Steiner routing trees, grid border circuits, discrepancy, Green functions, Hamiltonian cycle

### Abstract

For the grid state sums of OpenAI’s “Paths, trees and grids separate Valiant’s hierarchy”, we determine how much a two-hub Euclidean price comparison gains when each cut may choose its terminal placement from a list. With d vertices and w bits per edge, the critical size among fixed powers is d^(2/3). At that power both selector rules attain a bridge budget of order w^(3/2), and for 2/3 < a < 1 a list of size d^a gives order w^(2/(2−a)). We identify two logarithmic crossover scales and bound the linear endpoint to within iterated logarithms. Fixed supplier trees, including Euclidean Steiner routing, preserve the single-placement orders. For real capacities in [1/2, 2] the least fixed bridge for the small-boundary entropy estimate is 8/3. A slab of logarithmic thickness attains the optimal bounded-load order in the direct common-site comparison, yielding an all-field border circuit lower bound of exp(Ω((ln n)^(3/2)/(ln ln n)^(1/4))) on cubic grids. We also give a unit-multiplicity binary grid projection of directed Hamiltonian cycle of order a with side O(a log a) and a dimension-independent obstruction for products of real trees and Hadamard manifolds.

The [first edition](https://doi.org/10.5281/zenodo.25507740) is preserved at [the original commit](https://github.com/u5n/euclidean-tensor-prices/tree/cd53802bdd28a2d91ee4437666fc1d71663b1b71/paper_grid). Its title appears in the unchanged Lean metadata. The earlier notes under [02_grid](../02_grid/limits.md) use the original equation numbers.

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

## Attribution

Haozun Huang led the problem design and assumes responsibility for the mathematical claims, software and references. OpenAI Codex assisted with derivations, drafting, editing, code and Lean. Each manuscript includes its own disclosure and formalization boundary. The [OpenAI 379 inventory](https://github.com/openai/math/blob/main/lean/docs/379.md) describes the upstream scope.
