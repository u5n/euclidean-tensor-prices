# Source and attribution checks for Paper A

Checked 22 December 2026 against the 15 entries of the [single-file manuscript](../paper_grid/main.tex). All 16 reference URLs returned HTTP 200 after redirects and are present in the PDF. All works are dated 2026. The five Hexagon records use that platform’s versioned abstract routes. The two arXiv links use independent versioned identifiers. The four Zenodo links identify editions, and the five repository links include full commit hashes.

| Entry | Verified source | Attribution and use |
|---|---|---|
| 1 · price | [GitHub 25d68c071b48](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) | OpenAI · Theorem 1.1 and Lemma 2.1 supply normalization and closure. Theorem 4.3 and Lemma 4.4 concern spectral geometry. |
| 2 · grid | [GitHub 25d68c071b48](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026) | OpenAI · Theorems 3.1 and 4.1 and Lemmas 2.1, 3.2 and 4.2 cover the pricing, projection, original square comparison and balanced decomposition. |
| 3 · hc | [GitHub 25d68c071b48](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026) | OpenAI · Theorem 1.1 supplies the cycle bound with a characteristic-dependent size threshold. Lemma 2.1 gives the sum comparison. |
| 4 · scope | [GitHub 25d68c071b48](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/379.md) | OpenAI · The #379 scope document now uses its repository title and the same revision as the three preprints. |
| 5 · anth | [Hexagon 2611.00954v1](https://hexagonmath.org/abs/2611.00954v1) · [GitHub 6bb031d7ecd6](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b/vp-vnp) | Anthropic is the Hexagon organization. The PDF credits Claude and Anthropic. Theorem 1.1 and Corollary 1.2 state the complete-polynomial results. The linked repository contains Statement.lean. |
| 6 · zhou | [arXiv 2611.38525v3](https://arxiv.org/abs/2611.38525v3) | Huanyi Zhou · Theorem 6.22 covers simultaneous cut geometry with a free choice of unit direction on every edge. |
| 7 · weisz | [Zenodo 24647523](https://doi.org/10.5281/zenodo.24647523) | Benjamin Weisz · Version 1.0.1 on arbitrary grid placements. The parent record is 24647522. |
| 8 · twohub | [Hexagon 2612.01884v2](https://hexagonmath.org/abs/2612.01884v2) | GPT-6.3 Astra and GPT-6 Astra on the PDF, Floris Alderliefste as contributor. Theorems 1–2 and Lemmas 4–6 treat the bounded-load optimum and the span and rounding argument. |
| 9 · leblanc | [Hexagon 2612.02579v1](https://hexagonmath.org/abs/2612.02579v1) | Antoine-Auguste Le Blanc · Theorem A.1 already bounds two-supplier savings for many prescribed-size cuts in complete CAT(0) spaces. Proposition B.3 uses the grid Laplacian. The record and PDF use different titles, both identified in the bibliography. |
| 10 · ercan | [Hexagon 2612.03702v1](https://hexagonmath.org/abs/2612.03702v1) | Eren Ercan · Hereditary partial discrepancy and full rounding in general norms. |
| 11 · notik | [Zenodo 25337854](https://doi.org/10.5281/zenodo.25337854) | Esther Notik · Version 1 has a planar terminal restriction. Parent 25337853. |
| 12 · higuchi | [Zenodo 25408854](https://doi.org/10.5281/zenodo.25408854) | Joaquim Reizi Higuchi · Version 1.0.1 treats Gaussian norm for the square cluster state. Parent 25161514. |
| 13 · brand | [arXiv 2602.11975v1](https://arxiv.org/abs/2602.11975v1) | Cornelius Brand, Radu Curticapean, Petteri Kaski, Baitian Li, Ian Orzel, Tim Seppelt and Jiaheng Wang · Lemma 25 projects the permanent from grids. |
| 14 · motavalli | [Zenodo 25513070](https://doi.org/10.5281/zenodo.25513070) | Ali Reza Motavalli · The concept DOI ending in 25499342 resolves to multiple editions. The reference now pins version 1.4.0, record 25513070. |
| 15 · grenfell | [Hexagon 2612.03435v1](https://hexagonmath.org/abs/2612.03435v1) | Mack Grenfell · Shared labels in the asymptotic spectrum of tensors. The record and PDF share the main title. |

## Version boundaries

The [first edition](https://doi.org/10.5281/zenodo.25507740) and [2.0.0](https://doi.org/10.5281/zenodo.25511020) are separate snapshots under [parent 25507739](https://doi.org/10.5281/zenodo.25507739). The note on page 5 specifies which statements to cite with narrower quantifiers. In the table above, theorem and lemma numbers belong to the cited sources.
