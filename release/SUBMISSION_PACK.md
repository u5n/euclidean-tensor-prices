# Citation and release information

Haozun Huang · [ORCID 0009-0001-3656-0400](https://orcid.org/0009-0001-3656-0400) · [GitHub](https://github.com/u5n/euclidean-tensor-prices) · [MIT](../LICENSE)

The manuscripts are independent preprints. The companion Lean software formalizes selected supporting lemmas.

## A · Grid geometry and algebraic circuits

**Title** — Sharp Two-Hub Euclidean Tensor-Price Ceilings on Planar Lattices

**Subtitle** — Adaptive Placement Lists, Zero-Cost Commensurability, and Grid Circuit Lower Bounds

**Files** — [Manuscript, 23 pages](../paper_grid/main.pdf) · [Self-contained TeX](../paper_grid/main.tex) · [Exact checks](../02_grid/check.py) · [Recorded results](../02_grid/run.log)

**Subjects** — cs.CC, math.CO. **Keywords** — Euclidean tensor prices, square grids, two-hub comparison, spectral graph theory, discrepancy, adaptive placements, algebraic circuit complexity, border complexity.

### Abstract

How much rank can be excluded by comparing two suppliers across every balanced cut of a square grid? With $w$ bits per edge, the optimal uniform-charge bridge budget is of order $w^{3/2}/(\ln w)^{5/4}$. Summing the individual cut prices improves this by a factor of order $\sqrt{\ln w/\ln\ln w}$. The same optimized orders persist when each cut may choose its preferred geometry from up to $r^{1/16}$ independently fixed placements on a side-$r$ grid. The proof constructs many common cuts by random sign waves, control of directional variances and repeated partial coloring. We also bound the entropy of small-saving cuts at zero bridge cost under a denominator condition, exhibit a rational obstruction without that bound, and determine how deletion changes the thresholds. A lattice energy comparison extends the planar result to sparse sets of sites. The paper derives a direct all-field grid border circuit bound and gives a separate binary projection of directed Hamiltonian cycle, including characteristic two.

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
