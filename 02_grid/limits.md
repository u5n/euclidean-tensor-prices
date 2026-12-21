# 2 · Sharp Euclidean two-hub bounds on the square grid

**Status.** Proposed theorem with a proof and separate finite checks. The converse and the construction below are geometric. The circuit corollaries use the external results specified in [transfer.md](transfer.md). The bounds concern one common placement, a common rank budget, and the full family of balanced vertex cuts. They impose no ceiling on unrestricted circuit lower bounds.

## 1. What is optimized

Let $G$ be the $r$ by $r$ nearest-neighbor grid, $d=r^2$, $m=2r(r-1)$, $L=\ln r$. All asymptotics below are for sufficiently large $r$. Give each edge $w$ bits, with $w>0$ real for the geometric problem. Place the two incidences of each edge at arbitrary points $p_{ev}$ of a Euclidean space of any finite dimension. The incidence positions are fixed across cuts. Put
$$
 \ell_e=\|p_{ev}-p_{eu}\|,\quad T=\sum_e\ell_e,\quad
 W=\sqrt{2\pi}\,\mathbb E\max_{e,v}\langle g,p_{ev}\rangle .
$$
Only $W>0$ needs consideration. The diameter is at most $W$, by the two-point formula. For $d/3\le |A|\le2d/3$ and $h\ge0$ define the **saving per edge bit**
$$
 D_A(h)=\max_{z_+,z_-}\left[T-\sum_{e,v\in e}\|p_{ev}-z_{\sigma_v}\|-h\|z_+-z_-\|\right],
 \qquad \sigma_v=2\,1_A(v)-1 .
$$
Here and below the incidence sum counts both endpoints. Both hubs can be projected into the convex hull of the terminals. The actual logarithmic bridge budget is $wh$. Consider two tests, as in [Hexagon 2612.01884v2, §1](https://hexagonmath.org/2612.01884v2), specialized to the grid.

* **Uniform test U** requires $wD_A(h)>dW$ for every balanced cut.
* **Direct-sum test S** requires $\sum_A 2^{-wD_A(h)/W}<1$.

Use one representative per unordered cut. Counting both orders changes no asymptotic statement. U implies S. A positive saving at every cut is necessary for either.

**Theorem G.** The following orders hold with absolute constants.

1. With only positive savings required, the supremum of $h$ is $\Theta(r/\sqrt L)$.
2. To achieve $h=c r/\sqrt L$ for some fixed sufficiently small $c>0$, the infimum of feasible $w$ has order $d L^{3/2}$ for U and $d\sqrt L\ln L$ for S. The necessary bounds already hold for any feasible $h\ge r^{1/3}$, independently of $c$.
3. At fixed large $w$, allowing any grid side and any placements, the supremum of $wh$ is
$$
 \Theta\!\left(\frac{w^{3/2}}{(\ln w)^{5/4}}\right) \quad\text{for U},\qquad
 \Theta\!\left(\frac{w^{3/2}}{(\ln w)^{3/4}\sqrt{\ln\ln w}}\right) \quad\text{for S}.       \tag{2}
$$

Thus S improves the optimized bridge budget over U by a factor of order $\sqrt{\ln w/\ln\ln w}$ on this graph family. The all-graphs optimization in the cited two-hub theorem has the same order for both tests. No assertion here concerns non-Euclidean suppliers, a sparse set of cuts, or several bridges.

## 2. A placement that works

Orient the edges, let $B$ be the vertex by edge incidence matrix with $+1$ at the tail, and let $\mathcal L=BB^*$ be the grid Laplacian. Put $b_e=B_{\cdot e}$ and $f_e=\mathcal L^\dagger b_e$. Then
$$
 \sum_e (1_A^* b_e) f_e=1_A-\tfrac{|A|}{d}\mathbf 1,\qquad
 \max_e\|f_e\|^2\le C_0 L .
$$
This is the Green function used in [Le Blanc, Prop. B.3](https://hexagonmath.org/2612.02579v1). For completeness, the path has orthonormal modes $r^{-1/2}$ and $(2/r)^{1/2}\cos(\pi j(x-1/2)/r)$ for $1\le j<r$. Substitution gives eigenvalues $4\sin^2(\pi j/(2r))$, and summing geometric series gives orthogonality. In the product basis an edge difference is at most $C\sqrt{j^2+k^2}/r^2$, and the nonzero eigenvalue is at least $c(j^2+k^2)/r^2$. Summing the squared ratios over shells $\max(j,k)=s$ costs $O(\sum_{s<r}1/s)$.

Put $M^2=2C_0 L$, use a separate orthonormal family $e'_e$ perpendicular to the vertex space, and set
$$
 u_e=f_e/M+\sqrt{1-\|f_e\|^2/M^2}\,e'_e.
$$
Use $u_e,-u_e$ at the tail and head. The extra components serve a second purpose beyond normalization. For $a_A=\sum_e(1_A^*b_e)u_e$ and $t=|\partial A|$,
$$
 \|a_A\|^2=\frac{|A|(1-|A|/d)}{M^2}
 +\sum_{e\in\partial A}(1-\|f_e\|^2/M^2)
 \ \ge\ c_1(d/L+t).                                          \tag{3}
$$
The Gaussian exponential-moment bound for $2m$ unit vectors gives $W\le C\sqrt L$. For $h=c r/\sqrt L$ with $c$ small enough, $h\le\|a_A\|/2$ on every balanced cut. Put the hubs at $\pm s a_A/\|a_A\|$. The tangent bound $\|u-z\|\le1-\langle u,z\rangle+\|z\|^2/2$ for unit $u$ gives a saving at least $2s(\|a_A\|-h)-ms^2$. Optimizing $s\ge0$ yields
$$
 D_A(h)\ge(\|a_A\|-h)^2/m\ge c_2(L^{-1}+t/d).                \tag{4}
$$
This proves sufficiency for U. For S use connectivity. A cut boundary determines the vertex signs up to global negation by propagating them along paths. Thus there are at most $\binom mt$ unordered cuts of boundary size $t$. The full sum is bounded by
$$
 2^{-c_3 w/L^{3/2}}\big(1+2^{-c_3w/(d\sqrt L)}\big)^m.       \tag{5}
$$
For $w\ge C d\sqrt L\ln L$ with $C$ sufficiently large, the natural log of the second factor is at most $2d/L^2$ and that of the first is at most $-c_4d\ln L/L$. This proves strict feasibility even if both orders are counted.

## 3. A grid signing estimate

The key issue in the converse is finding many cuts with **both** small net edge vectors and stable quadratic estimates. We give all details. Constants denoted by $C,c$ may change. Let $b=\lfloor r^{1/16}\rfloor$. Partition the grid into boxes by translating the side-$b$ square tiling of the integer lattice and clipping at the boundary. There are $O(d/b^2)$ boxes.

### 3.1 A random sign wave inside one box

On the frequency torus $[-1/2,1/2)^2$ take $\theta$ with density proportional to $|\theta|^{-2}$ on $b^{-1/2}\le|\theta|\le 1/4$. Its normalizing multiplier is $O(1/\ln b)$. Choose an independent uniform phase $\varphi$ modulo one and set
$$
 s_v=\operatorname{sgn}\cos(2\pi(\langle\theta,v\rangle+\varphi)).
$$
Ties have measure zero. The second moments are those of a stationary process with spectral density $F$ satisfying, almost everywhere,
$$
 F(\xi)\le \frac{C}{\ln b}\min(b,|\xi|^{-2}).                \tag{6}
$$
To see this, the Fourier coefficients of the scalar square wave have $c_0=0$, $|c_j|\le C/|j|$ by direct integration. Averaging over the phase, Parseval gives a mixture of the laws of $j\theta\bmod1$ with weights $|c_j|^2$. The density of one such law at $\xi$ is the sum of $|j|^{-2}p((\xi+n)/j)$ over $n\in\mathbb Z^2$ for the original density $p$. The $n=0$ term is at most $C\min(b/j^2,|\xi|^{-2})/\ln b$. Nonzero shifts have $|\xi+n|\ge c|n|$ and $|n|\le C(1+|j|)$, giving a total $O(\ln(2+|j|)/\ln b)$ by shells. Summing the weights proves (6).

Consequently, for Hilbert vectors $v_e$ on the oriented edges internal to a box,
$$
 \mathbb E\Big\|\sum_{e=ij}(s_i-s_j)v_e\Big\|^2
 \le \frac C{\ln b}\sum_e\|v_e\|^2.                          \tag{7}
$$
Orient edges in the positive coordinate directions, changing vector signs as needed. The Fourier polynomial of this sum has two parts, each a vector polynomial multiplied by $1-e^{2\pi i\xi_j}$. Its squared norm is at most $C|\xi|^2$ times the sum of their squared norms. Integrate with (6) and apply Parseval. For any vertex vectors $z_v$ the corresponding undifferenced bound is $Cb/\ln b$ times $\sum_v\|z_v\|^2$, by the supremum in (6).

### 3.2 Flips and rounding

Suppose each oriented edge has a vector $v_e$ with $\sum_e\|v_e\|^2\le U$, $U>0$. Set $a_v=\sum_e B_{ve}v_e$. Fix any bounded number of auxiliary vertex arrays $z_v^{(j)}$ in Hilbert spaces, with squared sums bounded by $Z_j$. Also give each vertex a vector $l_v$ of norm at most 5 in dimension $k\le C r^{1/8}$, including a coordinate equal to one. **There are at least $\exp(c d\ln L/L)$ distinct signings** satisfying
$$
 \Big\|\sum_v\sigma_v a_v\Big\|\le C\sqrt{U/L},\qquad
 \Big\|\sum_v\sigma_v z_v^{(j)}\Big\|\le C b\sqrt{Z_j},\qquad
 \Big\|\sum_v\sigma_v l_v\Big\|\le C b^2\sqrt{k}.             \tag{8}
$$
All are balanced since $b^2\sqrt{k}=O(r^{3/16})$.

Choose a tiling offset with $\sum_{\text{between boxes}}\|v_e\|^2\le U/b$ by averaging. Use independent waves in the boxes. For each box $B'$ consider the vector sum $\sum_{v\in B'}s_v a_v$. The internal-edge contributions have total expected squared norm, summed over boxes, at most $CU/L$ by (7). The edges leaving each box contribute vertex vectors whose total squared mass over boxes is at most $8U/b$ by degree four. The undifferenced estimate gives the same $CU/L$ bound for them. Use $\|a+b\|^2\le2\|a\|^2+2\|b\|^2$. Fix waves attaining this bound up to an absolute factor.

Independently flip each vertex sign with probability $p=1/L$. The sum of the expected squared box norms remains $O(U/L)$, by the squared mean plus $4p(1-p)\sum_v\|a_v\|^2$, where the sum is at most $8U$. With probability at least $1/2$ this bound holds with a larger constant and at least $pd/2$ flips occur, by Markov and the binomial variance bound. Each such pattern has probability at most $p^{pd/2}$, giving $\exp(\Omega(d\ln L/L))$ patterns. For every pattern the squared box sums for each auxiliary array total at most $b^2Z_j$ by Cauchy–Schwarz.

It remains to change whole-box signs. Use as the high-dimensional vector $R_i$ of box $i$ the direct sum of its signed $a$-sum divided by $\sqrt{U/L}$ and auxiliary sums divided by $b\sqrt{Z_j}$, omitting zero arrays. Thus $\sum_i\|R_i\|^2=O(1)$. Its low-dimensional vector $P_i$ is the signed $l$-sum, of norm at most $5b^2$.

Here is the rounding argument of [2612.01884v2, Lemma 5](https://hexagonmath.org/2612.01884v2) in these units. Start with $x_i=0$, maintain $\sum x_iP_i=0$, and freeze coordinates at $\pm1$. With $n>2k$ free coordinates choose a nonzero direction $c$ on them in the kernel of $P$ with
$\|\sum c_iR_i\|^2\le2\sum c_i^2\|R_i\|^2$.
Indeed the Gram matrix of the normalized free $R_i$, taking zero columns as zero, has trace at most $n$. Require $(c_i\|R_i\|)$ perpendicular to its eigenspaces with eigenvalue $>2$, fewer than $n/2$ constraints. The quadratic $\|\sum x_iR_i\|^2-2\sum x_i^2\|R_i\|^2$ is concave in that direction. Choose a boundary endpoint where it does not increase. At termination round the at most $2k$ remaining coordinates independently with the current means. The expected squared $P$ discrepancy is at most $50kb^4$ and that of $R$ is at most $3\sum_i\|R_i\|^2$. Markov's inequality with factor four gives a simultaneous outcome. This proves (8). Each output can come from at most $2^{O(d/b^2)}$ input patterns, since the rounding only flips entire boxes. That exponent is $o(d\ln L/L)$, proving the count.

## 4. Arbitrary incidence positions

Write $u_e$ for the unit vector from the head terminal to the tail terminal. For a zero-length edge take any unit vector, enlarging the space if needed. At incidence $a=(e,v)$ use $u_a=B_{ve}u_e$ and $p_a=p_{ev}$. Let $P_a=I-u_a u_a^*$ and
$$
 \rho=C_*W/\sqrt L,\qquad
 t_a=t_e=\min(1,\rho^2/\ell_e^2),\qquad
 U=\sum_a t_a,\qquad Q=\sum_a t_a P_a .
$$
Take $t_e=1$ at length zero. In particular $c d/L\le U\le4d$. Let $v_0$ be a unit top eigenvector of $\sum_a t_a u_a u_a^*$, so $Qv_0=\lambda v_0$ and $Q\ge U/2$ on $v_0^\perp$, by the trace $U$ of that sum.

There exists a subspace $E$ containing $v_0$, of dimension $O(r^{1/8})$, with $\|(I-\Pi_E)u_e\|^2\le t_e$ for all edges. This is the Gaussian span argument of [2612.01884v2, Lemma 4](https://hexagonmath.org/2612.01884v2). Greedily select terminal differences at distance $>\rho$ from the preceding span. If $n=\lceil r^{1/8}\rceil$ are selected, conditional on the earlier Gaussian coordinates each new scalar projection has standard deviation at least $\rho$. A symmetric interval has largest Gaussian mass at zero shift. Thus the probability that all absolute projections are at most $\rho\sqrt{\ln n}$ is at most $\Pr(|Z|\le\sqrt{\ln n})^n=o(1)$ for a standard normal $Z$, by integrating its density over $[\sqrt{\ln n},\sqrt{\ln n}+1/\sqrt{\ln n}]$. Their maximum is at most the scalar range of the terminals, whose expectation is $\sqrt{2/\pi}W$. This contradicts the definition of $\rho$ for large absolute $C_*$. Adjoin $v_0$ at the end.

Apply (8) to $v_e=(I-\Pi_E)u_e$ and $l_v=(1,\sum_{a\text{ at }v}\Pi_E u_a)$. Use the following auxiliary arrays, adding the listed contributions at each vertex. The factor four from this addition is absorbed into the constants. Choose $m_0$ minimizing $F_0=\sum_a t_a\|P_a(p_a-m_0)\|^2$ by finite-dimensional least squares.

| Incidence contribution | Bound on total squared mass before grouping |
|---|---|
| $t_a$ | $U$ |
| $t_a u_a u_a^*$ with Hilbert–Schmidt norm | $U$ |
| $t_aP_a v_0$ | $\lambda$ |
| $t_aP_a(p_a-m_0)$ | $F_0$ |

For each resulting cut set $R=\frac12\sum_a\sigma_v u_a$ and $J=\sum_a \sigma_v t_aP_a$. We have
$$
 \|\Pi_E R\|\le C r^{3/16},\qquad
 \|(I-\Pi_E)R\|\le C\sqrt{U/L},\qquad
 \|Jx\|\le Cb\|Q^{1/2}x\| \quad\text{for all }x.              \tag{9}
$$
Indeed $J$ is the signed scalar sum times $I$ minus the signed rank-one sum, so its operator norm is $O(b\sqrt U)$. Its value at $v_0$ has norm $O(b\sqrt\lambda)$. Decompose $x$ along $v_0$ and its orthogonal complement. This also proves (9) for singular $Q$.

Write $y=z_+-z_-$, $s=\|y\|$, $m_*=(z_++z_-)/2$ and $r_a=p_a-m_*-\sigma_v y/2$. Define
$$
 s_a=\|r_a\|-\langle u_a,r_a\rangle\ge0,\quad S_0=\sum_a s_a .
$$
Summing gives the exact objective $\langle R,y\rangle-hs-S_0$. This already implies $h<\|R\|\le Cr/\sqrt L$ for positive saving. To bound the actual saving, suppose the objective is positive at the maximizing hubs. Then $s\le W$ and $S_0\le CrW/\sqrt L$. For the two incidences $a,a'$ of an edge,
$$
 \|r_a\|+\|r_{a'}\|\le\ell_e+s+s_a+s_{a'},\qquad
 \|P_a r_a\|^2\le2s_a\|r_a\|.
$$
It follows by weighted Cauchy–Schwarz that
$$
 \Big\|\sum_a\sigma_v t_aP_a r_a\Big\|
 \le \sqrt{2S_0\sum_a t_a^2\|r_a\|}
 \le C\sqrt{S_0 U(\rho+s)}.                                  \tag{10}
$$
Here $t_e\ell_e\le\rho$ and $S_0=O(U\rho)$ since $U\gtrsim d/L$. In particular this argument controls short wires without a common lower bound on their lengths.

Least squares at $m_0$ gives
$$
 F_0+\|Q^{1/2}(m_*-m_0)\|^2
 =\sum_a t_a\|P_a(p_a-m_*)\|^2\le4WS_0+Us^2/2.
$$
The last inequality uses $\|r_a\|\le W$. Expand the vector on the left of (10) as
$$
 \sum_a\sigma_v t_aP_a(p_a-m_0)-J(m_*-m_0)-Qy/2 .
$$
The last row of the auxiliary table, (9), and the preceding least-squares identity show that
$$
 U\|\Pi_{E^\perp} y\|\le C\left(\sqrt{S_0U(\rho+s)}
              +b\sqrt{WS_0}+b\sqrt U\,s\right).
$$
We used $v_0\in E$ and $\|Qy\|\ge(U/2)\|\Pi_{v_0^\perp}y\|$. The middle term is absorbed by the first because $b^2W\le U\rho$ for large $r$. Thus (9) yields
$$
 \langle R,y\rangle-hs-S_0
 \le (Cr^{3/16}+Cb/\sqrt L-h)s+
 C\sqrt{S_0(\rho+s)/L}-S_0.
$$
Maximizing the last two terms over $S_0\ge0$ costs $O((\rho+s)/L)$. For $h\ge r^{1/3}$ the $s$ coefficient is nonpositive, proving
$$
 D_A(h)\le C W/L^{3/2}
 \quad\text{for at least }\exp(c d\ln L/L)\text{ unordered balanced cuts}.      \tag{11}
$$
Cuts with nonpositive objective already obey (11). Identifying complementary signs loses at most a factor two. U now forces $w\gtrsim d L^{3/2}$. For S the sum is at least $\exp(c d\ln L/L)2^{-Cw/L^{3/2}}$, giving $w\gtrsim d\sqrt L\ln L$. This proves parts 1 and 2.

## 5. Optimizing the side

For completeness a weak estimate handles $h<r^{1/3}$. On independent uniform signs $\mathbb E\|R\|^2\le4d$ by degree four, and the probability of imbalance tends to zero by Chebyshev. Hence $\exp(\Omega(d))$ balanced cuts satisfy $D_A(h)\le W\|R\|\le CrW$. Either test forces $r=O(w)$, so this low-$h$ range contributes at most $O(w^{4/3})$. Bounded sides contribute $O(w)$ by the first-order bound. For $r<w^{1/3}$ the elementary $O(r)$ balanced-cut bound on $h$ also suffices.

In the remaining range $\ln r\asymp\ln w$. Insert the two necessary estimates for $w$ into $wh\lesssim wr/\sqrt L$. For the reverse bounds take $r$ to be a small constant times $\sqrt w/(\ln w)^{3/4}$ for U, or $\sqrt w/((\ln w)^{1/4}\sqrt{\ln\ln w})$ for S, rounded down. Section 2 supplies feasibility. This proves (2).
