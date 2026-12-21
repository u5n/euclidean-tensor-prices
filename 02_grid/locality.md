# G-local · Beyond square grids

**Geometric consequence.** Within the two tests U and S, optimizing over *all* bounded-range interactions on arbitrary subsets of a two-dimensional lattice has the same order as optimizing over square grids alone. One can also allow certain long wires, including a sublinear total load of arbitrary additional interactions. The statement concerns a common placement and the same bridge budget at each cut. All coordinates of the lattice below label **graph vertices**. They have no relation to the dimension or positions of the priced terminals.

## 1. A class with long edges

Let $d$ be the number of vertices of a loopless graph with positive real capacities $\mu_e$, maximum total incident capacity at most $B$ (fixed), and total capacity $M=\sum_e\mu_e$. Use [G+](profile.md) with these weights, $r=\sqrt d$, $L=\ln r$. This choice of $r$ does not impose any aspect ratio. Constants may depend on the fixed parameters. Take any fixed $\epsilon>0$.

Map the vertices injectively into a finite rectangular subgrid $\Gamma$ of $\mathbb Z^2$. Separate off a set $X$ of edges of total capacity at most $M d^{-\epsilon}$, possibly empty. For every real function $f$ on $\Gamma$ require
$$
 \sum_{e=ij\notin X}\mu_e(f(i)-f(j))^2
 \ \le K\sum_{ab\in E(\Gamma)}(f(a)-f(b))^2.                       \tag{20}
$$
Here $K$ is fixed. For example it suffices to route each nonexceptional edge over a lattice path $\pi_e$ with $\sum_{e:\,ab\in\pi_e}\mu_e|\pi_e|\le K$ on every lattice edge, by path Cauchy–Schwarz. Simple paths suffice. In particular any fixed range in the lattice with bounded incident capacity works by coordinate paths. Arbitrarily many unoccupied lattice points are allowed.

**Theorem.** For every placement with $W>0$ and all large $d$ the following hold.

* Positive savings on every balanced cut force $h=O(\sqrt{d/L})$.
* If $M\ge r^{1/3}$, for every $1/L\le p\le1/16$ at least $\exp(dH(p)-O(d r^{-\alpha}))$ unordered balanced cuts satisfy $D_A(B)/W\le C p/\sqrt L$, for some fixed $\alpha>0$.
* For fixed-range graphs with $X=\varnothing$ the second assertion holds for all $M$. If $M<r^{1/3}$ in that case, it even holds at cost zero.

It follows that over the class satisfying (20), optimizing over $d$, weights, graphs and placements at fixed $w$, the supremum of $wh$ is at most
$$
 O\left(w^{3/2}(\ln w)^{-5/4}\right)\text{ for U},\qquad
 O\left(w^{3/2}(\ln w)^{-3/4}(\ln\ln w)^{-1/2}\right)\text{ for S}.
$$
Both orders are attained whenever the permitted class includes the square grids with fixed positive uniform capacity. This covers every $B,K>0$ if the only restrictions are the ones above, by scaling the grid capacity. For fixed sides the deletion lower bounds in (19) apply in the stated cost and mass ranges, independently of any connectivity assumption.

### Proof of the signing estimate on a sparse set of sites

Use the incidence matrix $C$ of the nonexceptional graph, with zero rows added at the unoccupied lattice points, and the lattice incidence matrix $A$. Write $D_\mu=\operatorname{diag}(\mu_e)$. The map $A^* f\mapsto D_\mu^{1/2} C^* f$ is well-defined with norm $\le\sqrt K$ by (20). Extend it by zero on the orthogonal complement of $\operatorname{im} A^*$. Its adjoint $J$ satisfies $AJ=C D_\mu^{1/2}$. Hence any vector array $\mu_e v_e$ on the nonexceptional edges has the **same divergence**, zero off occupied vertices, as a lattice array with squared mass at most $K\sum_e\mu_e\|v_e\|^2$. Apply $J$ to the array $\sqrt{\mu_e} v_e$ coordinatewise. This argument also works for a degenerate rectangle.

Let $b=\lfloor r^\beta\rfloor$ where $\beta=\min(1/64,\epsilon/4)$. Apply lines 67–98 of [G](limits.md) on the entire rectangle. To avoid losing entropy when nonempty boxes have few occupied points, group the boxes containing occupied points into collections of at most $2b^2$ occupied vertices. Greedy accumulation to at least $b^2$ gives $O(d/b^2)$ collections including the last remainder. In the wave expectation the sum of squared collection sums equals in expectation the sum of squared box sums, because distinct boxes have independent mean-zero signed sums. Empty boxes have zero divergence everywhere. Fix good waves **after** this grouping. Only the occupied points participate in the shell flips and low-dimensional rounding. The proofs of (14) and (16) now apply with collections in place of boxes. The changes are constant factors in the auxiliary and low errors.

For the high component of (16) use $v_e=\Pi_{E^\perp}u_e$. Its transported squared mass is at most $K U$, where $U=\sum_a\mu_e t_a\gtrsim M/L$ includes all incidences. Add the exceptional divergence as an auxiliary vertex array. Its squared mass is at most $2B M d^{-\epsilon}$ by weighted Cauchy–Schwarz at vertices. Thus its signed norm is at most $C b\sqrt{M d^{-\epsilon}}\le C\sqrt{pU}$. The low coordinates and the other four arrays always use **all** incidences, with constants depending on $B$. For example the squared norm of a grouped signed scalar array before signing, $\sum_i(\sum_{a\text{ at }i}\mu_e t_a)^2$, is at most $BU$. For a grouped vector array use $\|\sum_{a\text{ at }i}\mu_e h_a\|^2\le B\sum_{a\text{ at }i}\mu_e\|h_a\|^2$. No degree bound on the unweighted graph is needed.

The first assertion follows by taking $v_e=u_e$ without any projection, the low coordinate one, and $p=1/L$. The high norm is $O(\sqrt{M/L})=O(\sqrt{d/L})$. Apply the first-order inequality $D_A(h)>0\Rightarrow\|R\|>h$.

### Proof of the saving bound for $M\ge r^{1/3}$

Use $\Lambda=\lambda_{\min}(\sum_a\mu_e P_a)$ **with** weights. When $\Lambda\ge r^{7/48}$ we still have $\lambda_{\min}(Q)\gtrsim r^{7/48}/L$. Equation (16) holds as just shown, with $K_r\le C r^{1/16}$. Repeat (17) and the rest of Step 2a of G+. The two size checks are $b^2W\le U\rho$ and $S_0\le C W(r^{1/16}+\sqrt U)=O(U\rho)$ for positive objective, both following from $U\gtrsim r^{1/3}/L$. The last quadratic error there is $O(WL r^{1/8-7/48})=o(W/L^{3/2})$. This proves the required count with $\alpha$ at most $2\beta$.

When $\Lambda<r^{7/48}$ let $v$ be the corresponding unit vector and $P=I-vv^*$. Apply the sorted pairing argument at the end of Step 2b of G+ to the scalar charges in $[-B,B]$. This gives $|\langle v,R\rangle|\le B$. Use independent pair orientations. For a constant fraction of orientations all of the following hold simultaneously, by the second-moment argument of (18).
$$
 |\sum_i\sigma_i|\le C\sqrt d,\quad
 |\sum_a\sigma_i\mu_e|\le C\sqrt M,\quad
 \|P R\|\le C\sqrt\Lambda,\quad
 \|\sum_a\sigma_i\mu_e P(p_a-\bar p)\|\le CW\sqrt M .
$$
In sums over incidences $a=(e,i)$, $\bar p$ is now the capacity-weighted mean. The squared mass bounds follow by the same vertex inequality with constant $B$, using $\sum_a\mu_e\|P u_a\|^2=\Lambda$. Each side has incident mass at least $M/2$ for large $d$. Weighted sign-class means and $\sum_a\mu_e\|P r_a\|^2\le4WS_0+2W^2\Lambda$ give
$$
 \|P y\|\le C(W/\sqrt M+\sqrt{WS_0/M}+W\sqrt{\Lambda/M}).
$$
Multiplying by $C\sqrt\Lambda$, subtracting $S_0$ and optimizing gives an upper bound on $D_A(B)/W$ of order
$\sqrt{\Lambda/M}+\Lambda/\sqrt M+\Lambda/M$.
Here $\Lambda/\sqrt M\le r^{-1/48}$, so the error is $o(L^{-3/2})$. The count in the small case follows from $H(1/16)<(\ln 2)/2$.

### Very small mass at fixed range

Assume every interaction has lattice distance at most a fixed $a$ and $M<r^{1/3}$. If $M=0$ the claim is immediate. Mark vertices of incident mass greater than $M/r^{3/4}$, at most $2r^{3/4}$ vertices. Take the occupied vertices within distance $aj$ of this set for $j=0,\ldots,\lfloor r^{1/2}\rfloor$. Every neighborhood contains $O_a(r^{7/4})=o(d)$ vertices. An edge meets at most one of their cut boundaries since distance to a set is 1-Lipschitz. One neighborhood therefore has boundary mass at most $CMr^{-1/2}$. If the marked set is empty use the empty neighborhood.

Give the chosen neighborhood sign $+1$ and choose independent uniform signs elsewhere. All internal edges of the neighborhood cancel in $R$, crossing edges cost at most $CMr^{-1/2}$ in norm, and the remaining contribution has second moment at most $CM^2 r^{-3/4}$ by the incident mass bound outside. With constant probability the cut is balanced and $\|R\|\le C r^{-1/24}$. These yield $\exp(d\ln2-O(r^{7/4}))$ cuts with $D_A(0)/W\le C r^{-1/24}$, as required.

### Optimizing over size

For arbitrary weights with load bound $B$, independent signs give $\mathbb E\|R\|^2\le B^2 d/4$. As in G line 183, either test implies $r=O_B(w)$. If $M<r^{1/3}$, every positive cut has $h<\|R\|\le M$, hence $wh=O_B(w^{4/3})$. Bounded $h$ costs only $O_B(w)$, and $r<w^{1/3}$ is handled by the first assertion. Otherwise $\ln r\asymp\ln w$. Take $p=1/L$ and insert the count into U or S exactly as in G. This proves the upper orders. Scaling all grid capacities by a fixed $s>0$ changes the savings to $s D_A(h/s)$, proving attainability.

## 2. The dimension distinction

For all bounded-range interactions with bounded incident load on arbitrary subsets of $\mathbb Z^j$, at fixed $w$ and fixed dimension $j$, the following orders hold after optimizing over graphs, sizes and placements. Assume the range permits nearest neighbors and the fixed load bound is positive.

| Dimension | Uniform U | Direct sum S |
|---|---|---|
| $1$ | $\Theta(w)$ | $\Theta(w)$ |
| $2$ | $\Theta(w^{3/2}/(\ln w)^{5/4})$ | $\Theta(w^{3/2}/((\ln w)^{3/4}\sqrt{\ln\ln w}))$ |
| fixed $j\ge3$ | $\Theta(w^{3/2}/(\ln w)^{1/4})$ | $\Theta(w^{3/2}/(\ln w)^{1/4})$ |

In one dimension split after the median vertex in coordinate order. A bounded number of sites can send any capacity across this cut, so $h$ is bounded. Two adjacent sites with opposite terminals attain order $w$. Part 1 proves the middle row. For the last row the upper bound is already the [all-graph result, Theorem 1](https://hexagonmath.org/2612.01884v2). Here is also a direct derivation in the present units.

Keep $r=\sqrt d$, independent of the physical side. As in the preceding optimization, it suffices to consider $h\ge r^{1/3}$ and $r\ge w^{1/3}$, hence $M\ge r^{1/3}$. Obtain (16) with $p=1/2$ and $b=1$ using the original low-coordinate rounding. To retain exponentially many outputs, group the vertices into pairs and a possible singleton. Choose all $2^d$ internal sign patterns. Each pattern has total squared high and auxiliary pair sums at most twice the input squared masses by Cauchy–Schwarz. Apply the rounding of G lines 102–106 directly to those pairs. At most $2^{\lceil d/2\rceil}$ patterns give the same output. The high edge array here is used through its vertex divergence, of squared mass $O_B(U)$. No lattice comparison is needed. In the large-$\Lambda$ regime Step 2a bounds $D_A/W$ by $O(1/\sqrt L)$ for exponentially many cuts. In the small regime sorted pairing gives the stronger polynomial error above. Both tests force $w\gtrsim d\sqrt L$. Since $h=O_B(\sqrt d)$, the upper bound follows.

For attainability use a three-dimensional side-$s$ cube, $d=s^3$. In the orthonormal product basis of the three path Laplacians, an edge difference at frequency $k\ne0$ is at most $C\|k\|/s^{5/2}$ and the eigenvalue is at least $c\|k\|^2/s^2$. Hence $\|{\cal L}^\dagger b_e\|^2\le C s^{-1}\sum_{0<\|k\|_\infty<s}\|k\|^{-2}=O(1)$ by shells. The padded Green placement of G now gives $\|a_A\|^2\gtrsim d$ for all balanced cuts and $D_A(h)/W\gtrsim 1/\sqrt{\ln d}$ for $h=c\sqrt d$. Choose $s$ so $d$ is a sufficiently small constant times $w/\sqrt{\ln w}$ up to rounding. This makes even U strict. A three-dimensional coordinate slice works in higher dimensions. No new unrestricted graph optimum is claimed.

The distinction is a constraint on the **two-hub certificate**. It gives no reduction of an arithmetic circuit to a finite-range Boolean circuit, and no ceiling on other tensor-price arguments.
