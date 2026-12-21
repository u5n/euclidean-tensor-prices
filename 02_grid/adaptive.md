# G-list · Choosing the geometry after seeing the cut

**Question.** A single placement is a strong restriction. Could a small list of placements, with free choice of the best one separately for every cut, evade the ceiling in G? The following gives a negative answer up to a polynomial list size. This is an upper limit even for this relaxation. An actual circuit proof cannot in general compare terms evaluated at different positions by a single direct-sum rule.

Use [G](limits.md) with equal edge widths. Allow $1\le t\le r^{1/16}$ arbitrary incidence placements, with independent ambient dimensions and positive widths $W_j$. For each cut use
$$
 F_A(h)=\max_{1\le j\le t}D_{A,j}(h)/W_j
$$
in place of $D_A(h)/W$ in both tests. The list is fixed before the cut. All medians, eigendirections and projections below are separate for each placement. No common coordinate system is assumed.

**Theorem G-list.** Both optimized thresholds and the positivity ceiling in G remain of the same order. More precisely, for $1/L\le p\le1/2$ there are at least
$$
 \exp(dH(p)-C d r^{-1/64})
 \quad\text{unordered balanced cuts with}\quad
 F_A(h)\le C p/\sqrt L\quad (h\ge r^{1/3}).                       \tag{21}
$$
The same cuts satisfy $\max_j\|R_j\|\le C(r^{7/32}+\sqrt{pd})$. In particular a list attaining positivity beyond a sufficiently large constant times $r/\sqrt L$ would need more than $r^{1/16}$ entries. If **every** placement has $\lambda_{\min}(\sum_a P_{a,j})\ge r^{1/2}$ the bound (21) holds already at $h=0$. The list size exponent is a sufficient range. Its optimal value is open here.

The main point is to avoid a factor $\sqrt t$ on the high components of (8). Applying the one-placement bound separately does not guarantee even a single common cut. The proof uses a covering and half-difference step related to [Hexagon 2612.01884v2, Lemma 6](https://hexagonmath.org/pdf/2612.01884v2#page=7). We make it iterative, remove high-variance directions, and simultaneously shrink the remaining squared masses.

## 1. Separate high-variance directions

Write $b=\lfloor r^{1/128}\rfloor$, $J_*=\lceil r^{1/8}\rceil$. In each placement start with the Gaussian span of G line 118 and the bottom eigenvector of $Q_j$. Add the first $J_*$ eigenvectors of $\sum_e u_{e,j}u_{e,j}^*$, or the whole space if smaller. Denote the resulting subspace by $E_j$. Its dimension is $O(J_*)$. For
$v_{e,j}=\Pi_{E_j^\perp}u_{e,j}$, $a_{i,j}=\sum_e B_{ie}v_{e,j}$, we have
$$
 \sum_e\|v_{e,j}\|^2\le U_j,\quad \|a_{i,j}\|\le4,\qquad
 \left\|\sum_i a_{i,j}a_{i,j}^*\right\|_{\rm op}\le C d/J_* .       \tag{22}
$$
The last estimate follows by testing on a unit vector, using degree four and twice counting each edge. The largest remaining directional eigenvalue is at most $m/J_*$ by trace. In the first estimate $U_j$ is the sum of the weights $t_a$ of G line 114 for placement $j$, so $c d/L\le U_j\le4d$.

Use one low vector per vertex consisting of the scalar one and the $t$ projected direction sums. Their **combined** dimension is $k=O(r^{3/16})$, and each placement's component has norm at most four. Use all four auxiliary arrays of G per placement.

## 2. Many choices with small squared box sums for all placements

Partition the grid deterministically into squares of side $b^2$, clipped at the edge. In each square independently translate and clip a side-$b$ tiling. The outer boundaries cut at most $O(d/b^2)$ edges. For a given placement their contribution to squared edge mass is at most that number since $\|v_{e,j}\|\le1$. Each other edge crosses a box boundary with probability at most $1/b$. Thus the expected between-box mass is at most $C U_j/b$, since $b\gg L$. The number of boxes is $O(d/b^2)$ for every offset choice.

Use independent waves inside the small boxes and independently flip each vertex with probability $p$. For box $i$ write $V_{ij}$ for its signed sum of $a_{\cdot,j}$. Equations (6)–(7) and the calculation on lines 98–100 of G, first conditional on offsets and then averaged, give
$$
 \mathbb E M_j\le C p U_j,\qquad M_j=\sum_i\|V_{ij}\|^2 .
$$
Sums in distinct outer squares use independent random choices. Even a boundary vertex uses a fixed input vector, with no sign from a neighboring square needed to form its box sum. The contribution of one outer square to $M_j$ is at most $16b^6$ by Cauchy–Schwarz and the vertex count. For independent nonnegative summands bounded by $D$, the variance of the sum is at most $D$ times its mean. Hence the probability of exceeding $2C pU_j$ is $O(b^6/(pU_j))$. Summed over the list this is $o(1)$.

The number of flips lies within $d^{2/3}$ of $pd$ with probability $1-o(1)$ by the variance bound. Fix all offsets and waves so that conditional probability at least $1/2$ over flips satisfies these requirements simultaneously. Each such pattern has probability at most $\exp(-dH(p)+O(d^{2/3}\ln d))$ by the formula for a particular Bernoulli outcome. This supplies the initial pattern count.

## 3. Simultaneous rounding of the box signs

Fix one initial pattern. For each placement and any subset $I$ of boxes set $M_j(I)=\sum_{i\in I}\|V_{ij}\|^2$. Uniformly in the pattern and $I$,
$$
 \|V_{ij}\|\le4b^2,\qquad
 \left\|\sum_{i\in I} V_{ij}V_{ij}^*\right\|_{\rm op}\le C b^2d/J_*    \tag{23}
$$
by within-box Cauchy–Schwarz and (22). Each auxiliary vertex array of squared mass bound $Z$ gives box sums of squared mass at most $b^2 Z$. We prove there are whole-box signs giving **simultaneously**
$$
 \text{high norm}_j\le C\sqrt{pU_j},\qquad
 \text{low norm}_j\le C r^{7/32},\qquad
 \text{auxiliary norm}\le C r^{1/8}\sqrt Z.                       \tag{24}
$$
The low bound also applies to the signed vertex count.

Start with all boxes unassigned. While $|I|$ exceeds $C_0 r^{3/16}\ln r$ for sufficiently large $C_0$, use the following step. Put $T=d r^{-1/64}$. For iid uniform signs $\xi$ on $I$, the squared high norm has mean $M_j(I)$ and variance at most
$$
 2\,\left\|\sum_{i\in I} V_{ij}V_{ij}^*\right\|_{\rm op} M_j(I).
$$
Indeed the centered sum is $2\sum_{i<i'}\xi_i\xi_{i'}\langle V_{ij},V_{i'j}\rangle$. Distinct unordered pair products are orthogonal, and the sum of squared inner products is bounded by the trace of the squared covariance operator. By Chebyshev, with probability $1-o(1)$ every high norm is at most $2\sqrt{\max(M_j(I),T)}$. The union error is $O(t b^2d/(J_* T))=O(r^{-1/32})$. For each auxiliary array use the bound $C b\sqrt{tZ}$ on its norm, valid simultaneously with probability at least $3/4$ by the second moment and union bound. Zero arrays are automatic. A fraction at least $1/2$ of all signings therefore pass both tests.

In the combined low coordinates the signed sums lie in $[-4d,4d]^k$. Partition that cube into cells of side $1/\sqrt k$, of Euclidean diameter at most one. Some cell contains a family of successful signings of relative size at least $\exp(-C_1 r^{3/16}\ln r)$ among **all** signings of $I$.

Fix one member $\xi$. There is another member $\xi'$ whose agreement set $I'$ with it satisfies
$$
 |I'|\le 3|I|/4,\qquad
 M_j(I')\le 3 M_j(I)/4\quad\text{whenever }M_j(I)\ge T.             \tag{25}
$$
For an unrestricted random second signing, agreements are independent fair bits. For nonnegative weights of total $M>0$ bounded by $D$, the chance to retain more than $3M/4$ is at most $\exp(-M/(8D))$. Indeed the centered exponential moment is bounded by $\prod_i\exp(\theta^2 w_i^2/8)$ using $\cosh x\le e^{x^2/2}$, then take $\theta=1/D$. Use $D=1$ for the cardinality and $D=16 b^4$ for each squared mass. The sum of these bad probabilities is strictly below the cell's relative size since $C_0$ can be large and $T/b^4\gg r^{3/16}\ln r$. This proves (25) without sampling independently *inside* the chosen cell.

Assign signs $(\xi_i-\xi'_i)/2$ on the disagreement set. Leave $I'$ unassigned. The newly assigned low norm is at most one and the high and auxiliary bounds of this step follow by the triangle inequality. There are $O(\ln r)$ steps. For each $j$ its successive high errors sum to $O(\sqrt{M_j}+\sqrt T\ln r)$ by (25). The second term is $o(\sqrt{pU_j})$ since $pU_j\gtrsim d/L^2$. Finish the remaining at most $n_0=C_0 r^{3/16}\ln r$ boxes arbitrarily. For each placement this costs at most $4b^2 n_0=O(r^{7/32})$ on its low and high norms, negligible for the high bound. For an auxiliary array the total cost including the remainder is $O(b(\sqrt t\ln r+\sqrt{n_0})\sqrt Z)=O(r^{1/8}\sqrt Z)$. This proves (24).

Whole-box signs preserve the initial pattern up to at most $2^{O(d/b^2)}$ preimages. The low scalar coordinate ensures balance, and complementary signs incur at most another factor two. Since $b^2\asymp r^{1/64}$, this leaves the count in (21).

## 4. From simultaneous signings to the optimized ceiling

For each placement separately, run G lines 129–174. Replace the low error by $C r^{7/32}$, the high error by $C\sqrt{pU}$ and the factor $b$ on the auxiliary errors by $r^{1/8}$. The absorption check is $r^{1/4}W\le U\rho$, which holds uniformly. The slack is $O(rW)=O(U\rho)$ at a positive maximum. The resulting objective is bounded by
$$
 (C r^{7/32}+C r^{1/8}\sqrt p-h)s+
 C\sqrt{pS_0(\rho+s)}-S_0 .
$$
Optimizing in $S_0$ adds $C'p(\rho+s)$. For $h\ge r^{1/3}$ the coefficient of $s$ is negative. This proves (21), and (24) gives the claimed first-order estimate. In the well-conditioned case use (17) instead. Now $\lambda\gtrsim r^{1/2}/L$, $r^{1/4}=o(\lambda)$, and the final error after quadratic optimization is $O(W L r^{7/16-1/2})=o(W/L^{3/2})$. This proves the zero-cost variant.

Take $p=1/L$ for the necessary U and S thresholds and the positivity ceiling. Sufficiency uses the single placement in G. To optimize over $r$, the only new case to check is $h<r^{1/3}$. Independent signs have $\mathbb E\sum_j\|R_j\|^2\le4td$. Thus exponentially many balanced cuts have $F_A(h)\le Cr\sqrt t$, forcing $r\le Cw\sqrt t\le Cw r^{1/32}$ for either test. Consequently $wh\le C w^{1+32/93}$, lower order than either optimized budget. The remaining side optimization is unchanged. The same entropy argument as (19) handles deletions in the range of (21).

The proof gives no claim for an unrestricted number of placements. If a placement may be designed separately for each cut, one can put all incidences of each sign at its own hub, at distance one between hubs. This yields $D_A(h)/W\ge|\partial A|-h$. Every balanced cut in the square grid has $\Omega(r)$ boundary edges. Indeed either at least $r/3$ rows are mixed, or both a full and an empty row exist, forcing every column to be mixed. This unrestricted rule thus escapes the order-$r/\sqrt L$ positivity ceiling.
