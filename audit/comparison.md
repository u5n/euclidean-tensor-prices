# Source comparison · December 22, 2026 (UTC+8)

These are live snapshots during the local morning. The cutoff is 04:27:30 local time for the two catalog runs including the retry. Later releases, incomplete indexes, ranking and version changes can all affect priority. Mathematical claims from the cited preprints are attributed to those sources. No external Lean development was independently rebuilt.

## Coverage and limits

[Opening](opening.json) ran from 03:57:40 to 03:58:10, with 45 requests. [Closing](closing.json) ran from 04:24:58 to 04:26:46, with 67 requests including extra queries prompted by the first pass. Two DataCite requests timed out and [both succeeded on retry](retry.json). The logs store URLs, retrieval times in UTC, response hashes and extracted records. [Document fingerprints](documents.json) identify the 14 PDF byte streams used for targeted reading or searching. A fingerprint makes a version comparable without redistributing it. Checks of titles and abstracts have smaller scope than reading a proof.

The requested list names seven services even when arXiv and ECCC count together. All were contacted in both runs. The following coverage applies to each active direction. No search result is treated as a certificate of novelty.

| Service | What was checked | Limitation or result |
|---|---|---|
| [DataCite](https://api.datacite.org/dois?prefix=10.5281&query=%22tensor%20price%22) and Zenodo | Prefix 10.5281, price, NOF, cylinder, grid and two-hub queries, individual records | Up to 50 rows per query. The top rows of one broad query changed order. The two requested Zenodo titles remained present. |
| [OpenAIRE](https://api.openaire.eu/search/publications?title=number%20on%20forehead&format=json) | Title queries for tensor price, number on forehead and arithmetic circuit lower bounds | Totals 66, 20 and 56. Samples 35, 20 and 35. The NOF query exposed the direct-sum paper and a Lean separator project. Many title matches were irrelevant. |
| [GitHub REST](https://api.github.com/repos/openai/math/contents/lean/docs/379.md) | Both scope files, Anthropic and Weis READMEs, last 100 updated [PalomarArchive](https://github.com/orgs/PalomarArchive/repositories) repositories and four organization searches including forks | The four file blobs were unchanged and agreed with their raw downloads. Repository-name searches do not index every Lean declaration. |
| [Hexagon](https://hexagonmath.org/search?q=tensor+price) | Requested identifiers, price and arithmetic queries, expanded checks for grid, forehead, two-hub, balanced cuts, MDS | The separate searches for square grid and forehead found records missed by the initial phrasings. |
| [arXiv](https://arxiv.org/list/cs.CC/2026-12?show=2000) | Version histories for the requested IDs and the available December cs.CC list, including cross-lists | 247 entries in the month sample. Targeted IDs were also checked separately, including papers outside this list. |
| [ECCC](https://eccc.weizmann.ac.il/year/2026/) | Home and year pages, then three individual reports | HTTP 200 served a maintenance notice in both runs. Indexed copies of [TR26-187](https://eccc.weizmann.ac.il/report/2026/187/), [TR26-324](https://eccc.weizmann.ac.il/report/2026/324/) and [TR26-359](https://eccc.weizmann.ac.il/report/2026/359/) concern a NOF separation, pointer chasing and noncommutative gates. Fresh ECCC coverage remains incomplete. |
| [Lemmata](https://lemmata.iol.berlin/s/cs-cc) | Computational complexity, [arithmetic circuits](https://lemmata.iol.berlin/t/arithmetic-circuits), [tensor rank](https://lemmata.iol.berlin/t/tensor-rank) | 34, 3 and 7 result links as parsed, with possible overlap and related links. Includes complete-graph rank and crossing decompositions. |

## 1. NOF and Boolean transfer

* [Zhu–Ren, 2612.29936v1, December 18](https://arxiv.org/abs/2612.29936v1) already use information-set centroids, duplicated letters and cancellation of first variations for a weighted word polynomial. The argument in Theorem A uses their construction. Its specific additions are the arbitrary-site median comparison, the halfspace-depth equality criterion and a two-bit protocol on the **same** coefficient table. [Zhu–Ren–Liu, 2612.30968v1](https://arxiv.org/abs/2612.30968v1) address ABP ordering and full-rank tests.
* [Weis, November 25](https://github.com/danielweis/list-distinctness-circuits) derives a superlinear Boolean bound using a particular exact network theorem. The tagged extension and price saturation do not invalidate that simulation. [Yianni–Allahyar, 2611.30887v1](https://arxiv.org/abs/2611.30887v1) report a $(17/7-o(1))n$ gate lower bound in one binary encoding with unrestricted two-input gates.
* [Tomar, 2612.00720v6, December 17](https://arxiv.org/abs/2612.00720v6) treats specific modular, threshold and linear models. The paper distinguishes unconditional claims from bounds using the Euclidean price theorem. The parity-check witness here has a top AND over binary parity checks. No lower bound against all threshold circuits follows. [2612.20597v1, December 13](https://arxiv.org/abs/2612.20597v1) has a conditional exact QFT gate result. The weak counting hypothesis matters.
* [CCC 2023, Matrix Multiplication and Number on the Forehead Communication](https://doi.org/10.4230/LIPIcs.CCC.2023.16) studies tensor communication and promises. [2612.17397v2](https://arxiv.org/abs/2612.17397v2) compares randomized and nondeterministic NOF. [Hexagon 2612.05003v1, December 20](https://hexagonmath.org/2612.05003v1) concerns the randomized cost of multiple copies. The results here address deterministic transcript cost and monotonicity under restrictions.

## 2. Geometric limits and circuits

The [OpenAI 379 inventory](https://github.com/openai/math/blob/main/lean/docs/379.md) lists seven manuscripts dated November 24 in the [overview](https://github.com/openai/math/blob/main/overview.tex). The price, grid and Hamiltonian-cycle manuscripts supply the inputs used here. The finite Fourier, tape multiplication, matrix multiplication and sunflower papers were inventoried. No conclusion here depends on deriving their headline exponents. [Anthropic 2611.00954v1](https://hexagonmath.org/2611.00954v1) dates to November 23. Its [repository](https://github.com/anthropics/formal-math/tree/main/vp-vnp) gives a different quantitative complete-polynomial result with the same permanent exception. Its [statement file](https://github.com/anthropics/formal-math/blob/main/vp-vnp/Statement.lean) counts variables and constants in the circuit list. The model change is explicit in the grid projection.

**Priority exclusions from [Zhou, 2611.38525v3, December 7](https://arxiv.org/abs/2611.38525v3)**

| Section | Prior result and boundary |
|---|---|
| §3, Thms 3.19, 3.23, 3.24 and Lemma 3.10 | Network elimination, median versus fractional matching capacity, tree criterion, log-sum pricing. A format supremum alone need not exhibit a single easy Boolean maximizer. |
| §4, Thms 4.7, 4.19 and Prop. 4.22 | Spectral relocation, the three-party region and higher-order nonconvexity. No characterization of the full spectrum is claimed here. |
| §5, Thms 5.2, 5.8, 5.17, 5.25, 5.26 | Conic bounds, hypergraph comparisons, three-part lower bounds and exact odd graph-format rank exponent $m+1/(8(2m-1))$ at order $2m+1$. This is a rank statement. |
| §6, Thms 6.12, 6.17, 6.22, 6.32 and Cor. 6.34 | General versus graph circuits, two-supplier transport, arbitrary unit edge directions and simultaneous cut bounds are already present. The unconditional worst-format interval goes from $\Omega(\sqrt k)$ to $O(k/\sqrt{\log k})$. Matching upper order needs no ports in that corollary. Theorem G optimizes one specified incidence graph with the selector charge retained. |

**Closest competing results**

1. [Weisz, Zenodo 24647523](https://doi.org/10.5281/zenodo.24647523) already isolates a quasi-polynomial ceiling for two hubs and discusses arbitrary grid placements. A generic ceiling would duplicate prior work.
2. [Hexagon 2612.01884v2](https://hexagonmath.org/2612.01884v2) optimizes over **all graphs** at bounded incident load. Its Theorem 1 gives the same order for U and S. Its span construction and rounding lemma are used explicitly in the proof here. Its Theorem 2 supplies the optional uniform indirect corollary.
3. [Le Blanc, Hexagon 2612.02579v1](https://hexagonmath.org/2612.02579v1) proves a conditional order-$r$ grid exponent for sufficiently large alphabets, with additional restricted coefficient-growth results. Appendix A gives a general many-cut obstruction and Prop. B.3 already uses the grid Green function. The specific comparison to scrutinize is the **logarithmic separation between U and S on one square grid**, including the wave signing and weighted transverse estimate. The Hamiltonian projection is presented as a consequence, with no priority claim.
4. [Notik, Zenodo 25337853](https://doi.org/10.5281/zenodo.25337853) resolves to [version 25337854](https://doi.org/10.5281/zenodo.25337854). It compares pairwise wires with shared bits on planar sites, including a triangle and center. That shape alone is prior art. [Higuchi, 25408854](https://doi.org/10.5281/zenodo.25408854) reports conditional Gaussian correlation bounds for square cluster states. That norm and the degree-component border model here are distinct.
5. [Brand et al., Lemma 25](https://arxiv.org/abs/2602.11975) already project the permanent from binary grids with linear side overhead. The explicit circuit consequence in characteristic two uses the directed one-cycle polynomial instead. Compare [Grenfell, shared labels](https://hexagonmath.org/2612.03435v1) for the different setting of tree-metric terminal prices.

## 3. Scope only

The requested GitHub scope-file record for 378 and the title of Hexagon 2610.00577v1 were identified. No algorithm, amplification route or resulting circuit theorem in this direction is supplied.

## 4. Lean scope

[OpenAI's scope record](https://github.com/openai/math/blob/main/lean/docs/379.md) includes finite-dimensional prices, qualitative grid border hardness, and the hierarchy. It explicitly excludes the displayed quantitative grid rate and the strongest quantitative Hamiltonian-cycle/permanent border rate. No NOF transfer for the present witness is listed. The 378 inventory contains no circuit claim with this interface. [Zenodo 24837069](https://doi.org/10.5281/zenodo.24837069) already advertises Lean support for NOF separators and cylinders. [Zenodo 24648121](https://doi.org/10.5281/zenodo.24648121) advertises finite grid and placement certificates. [Lemmata's crossing record](https://lemmata.iol.berlin/html/2611.00018) and [complete-graph rank record](https://lemmata.iol.berlin/html/2611.00022) also rule out claiming a first generic tensor formalization. The [local inventory](../04_lean/README.md) states exactly what was checked.
