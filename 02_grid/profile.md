# G+ · The distribution of small two-hub savings

**Proposed strengthening of [G](limits.md).** The converse holds even at zero bridge cost. There is a sharp scale for each of a range of cut counts, including after deleting cuts. A commensurability hypothesis on edge widths has a real role at zero cost. The [proof audit](review.md) uses the original equation numbers.

## Statement

Use the square grid, terminals, width $W>0$, $d=r^2$, $L=\ln r$ and one representative of each unordered balanced cut as in G. All constants below are absolute and $r$ is sufficiently large. Permit edge capacities $1/2\le\mu_e\le2$. Multiply both the length of edge $e$ and its two terminal costs in the objective by $\mu_e$. The bridge penalty is still $h\|z_+-z_-\|$. Write $D_A(h)$ for this adjusted maximum. The original problem has $\mu_e=1$.

Let $H(p)=-p\ln p-(1-p)\ln(1-p)$. Say the capacities have a common denominator $D$ if every $D\mu_e$ is integral. The symbol $D$ without a subscript denotes a positive integer.

**Theorem G+.** For every placement and every $1/L\le p\le1/2$, if $D\le r^{1/32}$ there are at least
$$
 \exp\{d H(p)-C d r^{-1/32}\}
 \quad\text{balanced cuts with}\quad
 D_A(0)/W\le C p/\sqrt L.                                         \tag{12}
$$
These cuts work for all $h\ge0$ by monotonicity. For arbitrary real capacities the same statement holds at $h=8$ for $1/L\le p\le1/16$. For either type of capacity there exists a **single placement**, independent of $p,h$, such that simultaneously on every balanced cut
$$
 D_A(h)/W\ge c(L^{-1}+|\partial A|/d)/\sqrt L
 \qquad (0\le h\le c r/\sqrt L).                                   \tag{13}
$$
Consequently the logarithm of the minimum possible number of cuts below the threshold $Kp/\sqrt L$ is $\Theta_K(dH(p))$ for a sufficiently large fixed $K$, in the common range of the two assertions. For a sufficiently small threshold $c'/L^{3/2}$ one can have no cuts below it. Constants in the horizontal scale matter. There is no assertion of an exact limiting distribution.

In particular G(2) holds uniformly throughout $0\le h\le c r/\sqrt L$ for equal capacities. Its necessity holds for every $h\ge0$. Both tests retain the optimized rates of G(3). These claims concern the geometric test. An application of a deletion result below would require independent control of which cut summands can be omitted.

## Step 1. Sharpening (8) by an exact flip count

Set $b=\lfloor r^{1/64}\rfloor$, $k=O(r^{1/16})$. In (8) allow any fixed absolute bound on the low vector norms and a fixed number of auxiliary arrays. Replace $\sqrt{U/L}$ there by $\sqrt{pU}$. Then the number of good signings is at least
$$
 \exp\{dH(p)-C(d/b^2+\ln d)\}.                                    \tag{14}
$$
The same proof gives $\sqrt{(p+1/L)U}$ for $0\le p\le1/2$, taking $H(0)=0$. Only the interval $p\ge1/L$ is needed. One can instead use the original $b,k$ with their original low error.

Indeed $\ln b\asymp L$ so the box-wave bound in [G, lines 67–98](limits.md#3-a-grid-signing-estimate) gives fixed signed vertex vectors $a'_v$ whose squared box sums total $O(U/L)$ and whose squared norms total at most $8U$. Change exactly $j=\lfloor pd\rfloor$ uniformly chosen signs. For distinct vertices the product of the two change signs has expectation
$$
 \eta=1-\frac{4j(d-j)}{d(d-1)}.
$$
For each box $B$ the expected squared new sum is
$\eta\|\sum_{v\in B}a'_v\|^2+(1-\eta)\sum_{v\in B}\|a'_v\|^2$.
Even when $\eta<0$ the sum of these expectations is at most $C(p+1/L)U$. Markov keeps at least half the shell. Its size is at least $\exp(dH(j/d))/(d+1)$, by taking the mode at $j$ of the binomial law of parameter $j/d$. Endpoint cases use the degenerate law. Rounding $pd$ costs $O(\ln d)$ in the exponent by integration of $H'$. The auxiliary box bound and whole-box rounding of (8) are unchanged after rescaling the first component. Each output has at most $2^{O(d/b^2)}$ preimages. This proves (14). The coordinate one guarantees balance.

The logarithmic order of this count at small $p$ is necessary already in (8). Give different edges orthonormal unit vectors and put $U=m$. Then the squared discrepancy is $4|\partial A|$. The condition $\le C p U$ permits at most $\sum_{t\le Cpm/4}\binom mt$ unordered cuts by connectivity. This is $\exp(O_C(dH(p)))$.

## Step 2. Distinguish the two conditioning regimes

Keep the unit directions $u_a$, projections $P_a$, $\rho=C_*W/\sqrt L$ and $t_a=\min(1,\rho^2/\ell_e^2)$ of G, with $t_a=1$ on collapsed edges. Use any unit direction with opposite incidence signs there. In this proof set
$$
 Q_*=\sum_a P_a,\quad \Lambda=\lambda_{\min}(Q_*),\quad
 \omega_a=\mu_e t_a,\quad U=\sum_a\omega_a,\quad Q=\sum_a\omega_a P_a .
$$
All ambient spaces are finite dimensional. Let $R=\frac12\sum_a\sigma_v\mu_e u_a$. For hubs in the convex hull use $m_*,y,s,r_a,s_a$ as in G and $S_0=\sum_a\mu_e s_a$. The unpenalized objective is exactly $\langle R,y\rangle-S_0$. The following elementary bound will be used in both regimes.
$$
 \sum_a\omega_a\|P_a r_a\|^2\le2W S_0.                              \tag{15}
$$
It follows from $\|P_a r_a\|^2=s_a(\|r_a\|+\langle u_a,r_a\rangle)$ and $\|r_a\|\le W$. Both hub projections into the convex hull are simultaneous and do not increase any of the charged distances.

### 2a. The case $\Lambda\ge r^{1/6}$

Here $\lambda=\lambda_{\min}(Q)\ge c r^{1/6}/L$ since $\ell_e\le W$. In particular $\lambda/b^2\to\infty$. Let $v_0$ be a bottom unit eigenvector of $Q$ and take the Gaussian span $E$ in G, line 118, with $n=\lceil r^{1/16}\rceil$, increasing the absolute $C_*$ if necessary. It contains $v_0$ and $\|(I-\Pi_E)u_e\|^2\le t_e$. On $v_0^\perp$ we have $Q\ge U I/2$ by the trace argument in G.

Use Step 1 with edge vectors $\mu_e(I-\Pi_E)u_e$, of total squared mass at most $U$, and low vectors $(1,\sum_{a\text{ at }v}\mu_e\Pi_Eu_a)$ of norm at most 9. In the four auxiliary inputs on lines 124–127 replace $t_a$ by $\omega_a$, including in the least-squares definition of $m_0,F_0$. Their squared sums before grouping are at most twice the old right sides in the new units, since $\omega_a^2\le2\omega_a$. With $J=\sum_a\sigma_v\omega_aP_a$ and $G_0=\sum_a\sigma_v\omega_aP_a(p_a-m_0)$ we obtain
$$
 \|\Pi_E R\|\le K_r=C r^{1/16},\quad
 \|\Pi_{E^\perp}R\|\le C\sqrt{pU},\quad
 \|Jx\|\le Cb\|Q^{1/2}x\|,\quad \|G_0\|\le Cb\sqrt{F_0}.             \tag{16}
$$
For the third estimate, the scalar and rank-one arrays bound the operator norm by $Cb\sqrt U$, and the third array bounds $\|Jv_0\|$ by $Cb\sqrt\lambda$. Apply the two bounds on the two orthogonal components of $x$.

For such a signing define $\Delta=m_*-m_0$,
$F=\sum_a\omega_a\|P_a(p_a-m_*)\|^2=F_0+\|Q^{1/2}\Delta\|^2$ and $Y^2=\langle Qy,y\rangle$. Expanding (15) **before** separating the hub displacement gives
$$
 2WS_0\ \ge\ F+Y^2/4-\langle G_0-J\Delta,y\rangle
 \ \ge\ F+Y^2/4-Cb\sqrt F\,s .
$$
Since $s\le Y/\sqrt\lambda$ and $Cb/\sqrt\lambda=o(1)$, the subtracted term is at most $F/2+Y^2/8$ for large $r$. Thus
$$
 F+Y^2\le16WS_0,\qquad S_0\ge \lambda s^2/(16W).                   \tag{17}
$$
This is the additional quadratic control missing from the linear treatment of low coordinates in the original proof.

Only a positive objective needs an upper bound. Then $S_0\le W\|R\|\le CrW=O(U\rho)$ since $U\gtrsim d/L$. Weighted Cauchy–Schwarz as in (10) gives
$$
 \|G_0-J\Delta-Qy/2\|^2
 =\|\sum_a\sigma_v\omega_aP_a r_a\|^2
 \le 2S_0\sum_a\mu_e t_a^2\|r_a\|\le C S_0 U(\rho+s).
$$
For the last step sum the two residual lengths on each edge using G line 143, $t_e\ell_e\le\rho$ and $t_e\le1$. By (16)–(17), $\|G_0-J\Delta\|\le Cb\sqrt{WS_0}$. Absorb this in the preceding bound after taking roots, using $b^2W\le U\rho$. Since $v_0\in E$,
$$
 U\|\Pi_{E^\perp}y\|\le 2\|Qy\|\le C\sqrt{S_0 U(\rho+s)} .
$$
The objective is therefore at most
$$
 \begin{aligned}
 K_r s+C\sqrt{p S_0(\rho+s)}-S_0
 &\le C' p\rho+(K_r+C'p)s-\lambda s^2/(32W)\\
 &\le C'p\rho+C''(K_r+C'p)^2 W/\lambda .
 \end{aligned}
$$
The two inequalities use the scalar square completion first on $S_0/2$, then on $s$. The last error is $O(W L r^{-1/24})=o(W/L^{3/2})$. This proves (12) by (14), after allowing for complementary signs. No common denominator was used here.

### 2b. The case $\Lambda<r^{1/6}$

This includes exactly parallel wires. Use a bottom unit eigenvector $v$ of **$Q_*$** and put $P=I-vv^*$, $q_e=1-\langle u_e,v\rangle^2$. Then $2\sum_e q_e=\Lambda$. First suppose the denominator condition holds.

Orient as in G. Round $\langle u_e,v\rangle$ to $j_e\in\{-1,1\}$ of the same sign, using $+1$ at zero. Write at vertex $i$
$$
 g_i=\sum_e B_{ie}D\mu_e j_e,\quad
 \epsilon_i=\sum_e B_{ie}\mu_e(\langle u_e,v\rangle-j_e),\quad
 T_i=P\sum_e B_{ie}\mu_e u_e .
$$
The integers $g_i$ sum to zero and satisfy $|g_i|\le8D$. Also $\sum_i|\epsilon_i|\le2\Lambda$ and $\sum_i\|T_i\|^2\le16\Lambda$ by $1-|x|\le1-x^2$ for $|x|\le1$ and degree four.

**Bounded zero sums.** A zero-sum list of integers in $[-B,B]$ splits into nonempty zero-sum groups of size at most $2B+1$. Take a shortest nonempty zero subsum. Order its entries by taking an entry of opposite sign to the running sum whenever this is nonzero. The remaining sum guarantees such an entry. The proper partial sums including the initial zero are distinct integers in $[-B,B]$, by minimality. Remove the group and repeat. This elementary version of an interval Davenport bound suffices. See [Sissokho, §1](https://www.impan.pl/shop/en/publication/transaction/download/product/81906#page=2) for sharper classical bounds.

**Partition.** Tile with clipped squares of side $a=\lfloor r^{1/4}\rfloor$. Choose a translate with $\sum_{\text{between tiles}}q_e\le\Lambda/(2a)$ by averaging. The integer total on a tile has magnitude at most $8Da$ by cancellation and its perimeter. Apply the zero-sum lemma to the tile totals. The resulting blocks $B'$ are unions of tiles with integer total zero. Each has at most $N_*=C D a^3$ vertices. There are $O(d/a^2)$ blocks. Only intertile edges can contribute to the block sums of $\epsilon_i$, so
$$
 \sum_{B'}\left|\sum_{i\in B'}\epsilon_i\right|\le 2\Lambda/a .
$$

**Many internal choices.** Within each block partition the individual integer charges into zero-sum groups of size at most $16D+1$. Set $M=r^{1/16}$. Reserve all groups containing a vertex with $|\epsilon_i|>M\Lambda/d$. They cover $O(Dd/M)$ vertices altogether, including none when $\Lambda=0$. From the unreserved groups reserve at most another $16D+1$ groups per block so the remaining multiplicity of every integer value is even. To do so represent each group by the parities of its counts in $\mathbb F_2^{16D+1}$. The sum of those vectors is a sum of a subset of a basis chosen from them. Reserve that subset. All reserved groups and all remaining vertices separately have integer total zero in each block.

Give every reserved vertex local sign $+1$. Within each remaining charge class in each block give half the vertices each sign, in all possible ways. The signed integer total of each block is zero. These choices give at least
$$
 \exp\{d\ln 2-C[Dd/M+(D^2+D\ln d)d/a^2]\}
$$
patterns, since $\binom n{n/2}\ge 2^n/(n+1)$ for even $n$. For **each** pattern the signed block sum of $\epsilon$ differs from its original total by at most $2|B'|M\Lambda/d$.

**Block signs.** Multiply the local signs by independent uniform signs, one per block. Write $\bar p$ for the mean of all incidence terminals, without capacity weights. With positive probability the resulting signs satisfy all four estimates
$$
 \begin{aligned}
 |\langle R,v\rangle|&\le C(\Lambda/a+M\Lambda\sqrt{N_*/d}),&
 \|P R\|&\le C\sqrt{N_*\Lambda},\\
 |\sum_i\sigma_i|&\le C\sqrt{N_*d},&
 \|\sum_{i}\sigma_i\sum_{a'\text{ at }i}P(p_{a'}-\bar p)\|
     &\le CW\sqrt{N_*d}.                                        \tag{18}
 \end{aligned}
$$
Indeed the integer parts vanish, the original error totals cost at most $2\Lambda/a$ by triangle inequality and the changed totals have second moment at most $4 M^2\Lambda^2 N_*/d$ after signing. For the other three sums, the second moment is at most $N_*$ times the squared mass of the vertex array by block Cauchy–Schwarz. Apply Markov with factor eight and a union bound, treating zero moments deterministically. The third estimate ensures balance. Block flipping loses at most $2^{O(d/a^2)}$ in the count, and identifying complements loses at most two. Since $D\le r^{1/32}$ the resulting count is at least $\exp(d\ln2-Cd r^{-1/32})$.

**Controlling both hubs.** For any incidence of $e$, $\|P-P_a\|_{\rm op}=\sqrt{q_e}$ by restricting to the span of the two unit normals. From $\mu_e\ge1/2$ and (15) with $t_a$ replaced by one,
$$
 \sum_a\|P r_a\|^2\le8WS_0+2W^2\Lambda .
$$
Each sign has at least $2d/3$ incidences by balance and minimum degree two. The last bound of (18) and the zero total centered sum put both projected sign-class means within $CW\sqrt{N_*/d}$ of $P\bar p$. The distance of either projected hub to its own projected mean is at most the root mean square of its projected residuals. Hence
$$
 \|P y\|\le C\left(W\sqrt{N_*/d}+\sqrt{WS_0/d}+W\sqrt{\Lambda/d}\right).
$$
Use $s\le W$ in the longitudinal term and complete the square on $\sqrt{S_0}$ in the transverse term. This bounds $D_A(0)/W$ by
$$
 C\left(\Lambda/a+M\Lambda\sqrt{N_*/d}
  +N_*\sqrt{\Lambda/d}+\Lambda\sqrt{N_*/d}+N_*\Lambda/d\right)
 \le C' r^{-1/12}.
$$
Here $N_*=O(r^{25/32})$. At $\Lambda=0$ the bound is zero even if the ambient space has dimension one. This proves (12) in the remaining regime.

**Real capacities at cost 8.** In this same small-$\Lambda$ regime sort the real numbers $v^*\sum_e B_{ie}\mu_e u_e\in[-8,8]$, adding a dummy zero with all other arrays zero if necessary. Give consecutive pairs opposite signs with independent random orientations. The signed scalar sum is bounded by the range 16 because the intervals are disjoint in length. Thus $|\langle R,v\rangle|\le8$, paid for by $8s$. The last three estimates of (18) hold with $N_*=2$ by the same second-moment argument. At least a constant fraction of $2^{\lceil d/2\rceil}$ orientations survive and the dummy sign is determined. This suffices since $H(1/16)<(\ln2)/2$. The transverse calculation above finishes the bound.

## Step 3. Attainment, a limit and an application

For (13) take the construction in G with $M^2=8C_0 L$ and replace $f_e/M$ by $f_e/(\mu_e M)$, adjusting the perpendicular component to keep the direction unit. Then the weighted cut sum has squared norm at least $|A|(1-|A|/d)/M^2+|\partial A|/8$. The tangent inequality costs $s^2\sum_e\mu_e$ in place of $ms^2$. The width bound is unchanged. This gives (13). Now $D_A(h)/W\le Kp/\sqrt L$ forces $|\partial A|\le C K d p$. Use the binomial bound in Step 1, or $2^d$ when $p$ is bounded below. This proves the asserted sharpness. The first-order ceiling $h=O(r/\sqrt L)$ for positivity still follows from Step 1 with $p=1/L$ applied directly to the vectors $\mu_e u_e$ and the constant low coordinate.

**Counterexample to dropping commensurability at zero cost.** Fix $0<\delta\le1/2$ and a rooted spanning tree. Orient tree edges away from the root $o$. Send $1/d$ from $o$ to every other vertex along its unique tree path, so the flow $f_e$ belongs to $[0,1]$ and $Bf=1_o-\mathbf1/d$. Give the remaining edges any orientation and flow zero. Take $\mu_e=1+\delta f_e$ and put every tail at $+1$, every head at $-1$. For each balanced cut
$$
 R=1_A^*B\mathbf1+\delta(1_A(o)-|A|/d),\qquad |R|\ge\delta/3 .
$$
The first term is integral and the second has magnitude between $\delta/3$ and $2\delta/3$. Both hubs can be restricted to $[-1,1]$, where the slack is identically zero. Thus $D_A(h)/W=(|R|-h)_+$, $W=2$. Taking $\delta=1/L$ already contradicts (12) at $p=1/L,h=0$. The example works with rational $\delta$ of comparable order. This does not locate the largest admissible denominator or the smallest universal positive cost.

### Deleting some balanced cuts

Let $0\le\kappa\le\kappa_0$ for a sufficiently small absolute constant, allow a choice of up to $\lfloor e^{\kappa d}\rfloor$ cuts to delete, and put
$$
 u=\max\{1/L,\ \kappa/\ln(1/\kappa)\}
$$
using zero for the ratio at zero. Keep the $dW$ charge in U. For capacities with the stated denominator and $0\le h\le c r/\sqrt L$, the optimized remaining tests have thresholds
$$
 w_{\rm U}=\Theta(d\sqrt L/u),\qquad
 w_{\rm S}=\Theta(d\sqrt L\ln(1/u)).                              \tag{19}
$$
At $\kappa=0$ the same orders hold with no deletions. The same formulas work for all allowed real capacities when $8\le h\le c r/\sqrt L$.

For necessity take $p=C_1 u\le1/16$, first choosing a large absolute $C_1$ and then small $\kappa_0$. Since $x\ln(1/x)$ is increasing near zero and $u\ln(1/u)\ge\kappa$, we can ensure $H(p)\ge 3 u\ln(1/u)$ uniformly. The loss $O(r^{-1/32})$ is $o(u\ln(1/u))$. After deletions at least $\exp(c d u\ln(1/u))$ cuts with $D_A/W\le C u/\sqrt L$ remain. Insert one of them into U and all of them into S.

For sufficiency take (13). If $u>1/L$, delete all cuts with $t=|\partial A|\le c_1du$. The count is at most $\exp(Cc_1du\ln(1/(c_1 u)))$ by the binomial tail bound for $m\le2d$. For small fixed $c_1$ this fits the budget because $u\ln(1/u)\le2\kappa$ in this case. If $u=1/L$, delete nothing. In both cases every surviving cut has $D_A/W\ge c_2(u+t/d)/\sqrt L$. This proves the U assertion. For S the sum is bounded by
$$
 \exp(-c_3 w u/\sqrt L)\big(1+\exp(-c_3 w/(d\sqrt L))\big)^m.
$$
At $w=C_2 d\sqrt L\ln(1/u)$ its log is at most $-c_3 C_2 d u\ln(1/u)+2d u^{c_3 C_2}<0$ for large fixed $C_2$. This proves (19). The optimized gap decreases from order $L/\ln L$ at fixed side with no deletions to a constant for fixed positive $\kappa$.
