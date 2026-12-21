# 4 · Reusable Lean 4 lemmas

**Status.** Twenty-seven public theorems checked in Lean 4.36.0. Both statement and solution modules contain complete proofs and use only Init. The files define the same public names and should be imported separately. Import `Solution` for reuse. [Challenge.lean](Challenge.lean) also carries proofs. Its original eight proofs use some different presentations, and the added proofs are shared text. The comparison checks that the statements match. It is not a second mathematical derivation.

| Public name under `PriceBarrier` | Mathematical content |
|---|---|
| `twoViewCriterion` | Two cylinder predicates suffice exactly when each fiber over the visible overlap is a rectangle. |
| `overlap` | When the shared coordinates uniquely determine a word, consistency of the two visible views is sufficient. |
| `taggedLift` | A copied register turns any ternary relation into the unique-tag projection of two cylinders. |
| `liftObstruction` | A predicate stable under those extensions that excludes all such cylinders has empty original support. |
| `boundaryRigidity` | On a rooted connected graph a cut boundary determines the bits up to simultaneous complementation. Connectivity means Boolean functions constant along edges are constant. |
| `splitSubmodular` | A finite sum of nonnegative integer split weights is submodular on intersecting sets. Without an intersection a single split separating two singletons would violate the inequality. |
| `minority_le_star` | Independent minority counts give a lower bound for a common center on a list of weighted splits. |
| `star_tight_iff` | Equality holds exactly when every positive-weight split puts at most half the entries opposite the chosen center, with repetitions allowed. |

The two visible inputs in the first statements are the two hidden symbols. The common argument collects the remaining symbols. Zero split weights are allowed. Finite rational weights reduce to integers by clearing denominators.

## Additional formal results

The following entries use the same namespace. Equation numbers refer to the named local files.

| Targets | Exact coverage |
|---|---|
| `boundedZeroPartition` | The bounded-charge lemma in [G+ Step 2b](../02_grid/profile.md). For any vertex type and integer weights bounded in absolute value by $b$, a list totaling zero is a permutation of the flattening of nonempty zero-sum blocks of length at most $2b+1$. The proof constructs a bounded partial-sum walk, extracts a repeated state and splits by induction. Repeated weights preserve the vertex labels. |
| `roundingEndpoint` | The concave quadratic step of (8) for positive endpoint distances and any nonpositive quadratic coefficient. |
| `hubCoercivity` | For $4m^2\le F Y^2$ and $4F+Y^2-4m\le 8WS_0$, with $F,Y^2\ge0$, proves $F+Y^2\le16WS_0$. In G+, the estimate on the mixed term yields the first premise once the minimum weighted eigenvalue dominates the box cost. |
| `paidBridge`, `quadraticBridge` | Scalar conclusions of (11) and Step 2a of G+. Set $q$ to the coefficient in the squared bound on the high inner product. The first uses $2\,\mathrm{low}+q\le2h$. The second assumes $a s^2\le S_0$ with $a>0$ and clears denominators in the final optimization. These and the preceding two estimates are generic over linearly ordered commutative rings with the indicated Lean instances. |
| `tagRoundTrip`, `tagLinear`, `tagAffineImage` | Both inverses, integer linearity, and the image of any constant plus one coordinate increment in [C, equation (2)](../01_nof/orbits.md). The outer `none` is the wildcard. The inner `none` of a legal symbol is the distinguished zero. |
| `binaryJointBoundary` | The two independent binary rows of length two having odd sums form a permutation matrix. This is the local algebra step for the binary boundary in C. |
| `disjointExpansion`, `evalLinear` | An explicit integral functional on disjointness rows representing an arbitrary function on Boolean words, with linearity in the input column. The recursive decomposition supplies a direct alternative to using a determinant. |
| `shearLinear`, `shearInverse`, `shearAffineImage` | The full first-leg linear map in D for all word lengths. These include its inverse and its action on arbitrary affine encodings, column by column. The target functions are integer-valued, so Boolean tables are a special case. |
| `shellMoment`, `shellPairMass`, `fixedShell` | The Gram-matrix form of the exact shell expectation in G+ Step 1. The first target sums signed entries, the second double-counts disagreements, and the third derives regularity from exchange symmetry and combines the identities. All denominators are cleared. The sample may be a multiset. Gram entries are integral, with diagonal terms determined by their two indices. |
| `roundingCount` | A finite Markov bound and a count using recovery of each good input from an output and a side record. The input list has no repetitions. Supply lists of distinct outputs and codes to interpret the result as a cardinality bound. In (8) the side record stores box flips. |
| `privateColumns` | In [E+](../01_nof/wide.md), one empty column and a private column per row recover the constant term and all integer row coefficients. |

**Boundary.** These are formal theorems about the specified finite or scalar assertions. Lean does not prove the Fourier estimate, Gaussian selection, Hilbert-space bounds, existence of all the signings, circuit simulation, probabilistic existence in E+, or the complete statements of G, G-list or E+. Instantiating the scalar premises from those analyses is an informal proof obligation.

## Reproduction

Run `python -B check.py` from this directory. The default toolchain is the supplied project-local Windows Lean. Set `LEAN_BIN` to the bin directory of a complete Lean 4.36.0 distribution for another installation. The script builds in a fresh temporary directory with warning failures, exports the exact targets from [comparator.json](comparator.json), compares statement dependencies and checks allowed axioms using the bundled Lake routines in [CompareLocal.lean](CompareLocal.lean). It additionally checks the solution export in Lean's default and paranoid checkers, lean4lean, NanoDa, con-leche and con-ron. The recorded [run](run.log) reports the actual axiom dependencies. The standalone comparison driver imports Lake solely for local verification.

The Windows host lacks the Linux namespace support required by Lake's isolated Comparator command. These checks use local exports. They provide no Palomar registration, sandboxed attestation or independent review of the informal interpretation. No dependency downloads or upstream builds were used.

## Provenance and readiness

The [Palomar preflight](PALOMAR_PREFLIGHT.md) records the applicable checks, the size advisory and the rendering support window. Use the completed [v0.4 metadata](formalization.yaml) and [Lake manifest](lake-manifest.json). The older [template](formalization.yaml.in) remains as an inactive historical source. The project is distributed under the [MIT license](LICENSE). The [citation file](CITATION.cff) identifies the human author and the accompanying manuscripts.

Haozun Huang led the problem design and assumes responsibility for this package. OpenAI Codex assisted with derivations and manuscript writing, generated Lean statements and proofs, and prepared the tests and documentation. No independent human review or publication priority is claimed. Both target modules contain complete proofs. The two checker modes for Lean and four other checker invocations are recorded in the existing log.

The [grid manuscript](../paper_grid/main.pdf) gives a proof map in Section 10. The [communication manuscript](../paper_nof/main.pdf) gives the other map in Section 6. The [source comparison](../audit/comparison.md) describes the upstream boundary. The split lemmas apply to discrete weighted cuts. They do not establish the halfspace-depth criterion by integration. Similarly the scalar bridge lemmas assume the bounds proved analytically in the grid paper. The only permitted axioms are `propext`, `Quot.sound` and `Classical.choice`. Actual dependencies are listed for each declaration in the log.
