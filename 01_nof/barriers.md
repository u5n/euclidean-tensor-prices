# 1 · When a two-bit protocol attains the largest tensor price

**Status.** An unconditional obstruction to a specified class of transfers, using the cited Euclidean price theorem. The interpolation argument below adapts Zhu–Ren. The new claim to check for priority is the simultaneous NOF obstruction, including the characterization of its placement test. The price theorem and the Nisan–Wigderson circuit bound are inputs. See the [shared comparison](../audit/comparison.md).

## A. Model and statement

Write $d=2r\ge4$, $|\Sigma|=q\ge2$, and take $C\subseteq\Sigma^d$ such that every projection onto $r$ coordinates is a bijection onto $\Sigma^r$. This is the index-one orthogonal array condition, also called the maximum distance separable (MDS) property here. Let $T$ be its indicator tensor over **any** field $K$. For the price estimates arbitrary nonzero weights on the codewords are allowed. Use a compatible, jointly convex Euclidean price $H$ as in [OpenAI, Euclidean geometry, Thms 1.1, 5.3 and 6.1](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026). A local linear map cannot increase it, products add, and a $q$-label shared on $S$ costs $wW(S)$, with
$$
w=\log_2 q,\qquad W(S)=\sqrt{2\pi}\,\mathbb E\max_{s\in S}\langle g,s\rangle
$$
for a standard Gaussian in the span. For $x=(x_1,\ldots,x_d)$ put
$$
M(x)=\min_z\sum_i\|x_i-z\|,\quad
L(x)=\sqrt{\pi/2}\,\mathbb E\min_a\sum_i|\langle g,x_i\rangle-a|.
$$

**Theorem A.** For every such placement, simultaneously,
$$
 w\max_{P}\sum_{ij\in P}\|x_i-x_j\|\ \le\ wL(x)\ \le\
 H(T;x)\ \le\ wM(x),                                      \tag{1}
$$
where $P$ ranges over perfect matchings. The last upper bound applies to every tensor of this format. The geometric tests $L(x)$ and $M(x)$ coincide **exactly** when some point $z$ has at most $r$ sites, counted with multiplicity, in each open halfspace bounded by a hyperplane through $z$. This is the condition of halfspace depth at least $1/2$. Thus $T$ is a simultaneous maximizer at every such placement, with no restriction on dimension. These include every collinear placement and all two-site cuts, balanced or otherwise.

In deterministic blackboard number-on-forehead (NOF), player $i$ sees all symbols other than its own and the answer is determined by the transcript. The indicator has cost exactly two bits. For $q=2^m\ge d$ it can be chosen in polynomial-size $\mathrm{AC}^0[2]$ on $N=dm$ bits. Consequently **every coordinatewise nondecreasing lower bound on communication obtained solely from the prices at any collection of these depth-$1/2$ placements, at the same fixed format, is at most two on every Boolean table**. The same collapse holds for a monotone predicate of those prices intended to exclude all small circuits. It suffices that the predicate accept a single table to force it to accept the easy one.

Here “exactly” characterizes equality of the two geometric tests. When $L<M$ this argument leaves the actual value of $H$ open.

### Proof of the price inequalities

A tensor can be prepared at one point and each leg sent to its destination by a wire of dimension $q$. Optimizing the point proves the upper bound. In a scalar projection the sum of the largest $r$ values minus the sum of the smallest $r$ equals the absolute deviation from any median. It dominates the sum of the distances of the projected pairs in any fixed matching. Taking expectations gives the first inequality since $\mathbb E|\langle g,u\rangle|=\sqrt{2/\pi}\|u\|$.

For the central inequality we extend the information-set calculation of [Zhu–Ren, Lemmas 3.5–3.6](https://arxiv.org/abs/2612.29936v1) to arbitrary terminal positions. Write $\mathcal I=\binom{[d]}r$, $v_I=r^{-1}\sum_{i\in I}x_i$, $V=\{v_I:I\in\mathcal I\}$. Sorting the scalar projections and using Gaussian symmetry gives $rW(V)=L(x)$. First assume all centroids are distinct.

Form $D$ by repeating each symbol of each weighted word in the slots $(I,i)$ with $i\in I$. At placement $X_{I,i}=x_i$ this is local basis copying. At $B_{I,i}=v_I$ each group sees an information set and can relabel it by the full word. A diagonal rescaling at one group removes the nonzero weights. Thus
$$
 H(D;X)\le H(T;x),\qquad H(D;B)=rwW(V).
$$
For $a=(I,i)$ change just its occurrence in $B$ to $v_I+t(v_I-x_i)$, writing $B^a$ for the list and $V^a$ for $V$ with the point $v_I$ **replaced**. Then
$$
 H(D;B^a)\le w W(V^a)+(r-1)w W(V).
$$
Indeed, share the symbol $i$ on $V^a$ and the other $r-1$ symbols of $I$ on $V$. The displaced site and $v_I$ output their own registers. Every other group reconstructs its tuple by the information-set bijection. One of these groups inserts the weight. These are linear operations on basis vectors.

For $J=\{(I,i):i\in I\}$ the identity $tX+\sum_{a\in J} B^a=(t+|J|)B$ and joint convexity yield
$$
 H(T;x)\ge rw W(V)-w\sum_{a\in J}\frac{W(V^a)-W(V)}{t}.
$$
Almost surely $g$ exposes a single centroid $v_I$. For small positive $t$ the derivative terms from losing centroids vanish, and the winning terms sum to $\langle g,\sum_{i\in I}(v_I-x_i)\rangle=0$. Each difference quotient of a maximum is bounded in absolute value by $|\langle g,v_I-x_i\rangle|$. Dominated convergence proves the claim. Generic arbitrarily small perturbations separate the centroids, since any equality is a proper linear constraint. Moving the legs costs at most $w\sum_i\|\Delta x_i\|$ in either direction. This and continuity of the finite Gaussian maximum handle coincidences, including a single common site.

### Exact equality criterion

At a depth-$1/2$ point $z$ the projection $\langle g,z\rangle$ is a scalar median for every $g$. Integrating the absolute deviations gives $L(x)=\sum_i\|x_i-z\|\ge M(x)$, hence equality. Conversely choose a geometric median $z$. For $L=M$ the nonnegative projected excess at the scalar $\langle g,z\rangle$ has integral zero. Thus this scalar is a median for almost every $g$. If some open halfspace through $z$ contained more than $r$ sites, those strict inequalities would persist on a nonempty open set of normals, a contradiction. The zero-dimensional case is immediate.

If a matching is concurrent at $z$, each open halfspace contains at most one endpoint per pair. The converse requires care. Write $b$ for the number of points at $z$, and group the remaining rays by unoriented lines with a chosen unit vector $u_j$ and signed multiplicity difference $a_j$. The median condition becomes
$$
  \left|\sum_j a_j\operatorname{sgn}\langle g,u_j\rangle\right|\le b
  \quad\text{almost everywhere}.
$$
When $b=0$, crossing only the hyperplane perpendicular to $u_j$ forces $a_j=0$ for every $j$. In one dimension there is just one such comparison. Pair opposite rays. When $b>0$ even the three corners of a nondegenerate triangle together with its centroid show why a pairing is too restrictive. No open halfplane through the centroid contains all three corners. In a perfect matching the segment joining two corners misses the segment from the centroid to the third corner. Thus at this four-site placement the MDS tensor strictly beats every perfect-matching tensor at the same alphabet and still has a two-bit protocol.

### Protocol and Boolean realization

Have players 1 and 2 each send one bit saying whether the visible word extends to a member of $C$. Positive answers give two words agreeing on $d-2\ge r$ positions. They are the same word, and the two views cover every position. One bit would leave the answer independent of the speaking player's symbol. Changing just that symbol in a valid word invalidates it, proving the lower bound. If an output player may use its private view, the first message alone suffices. Even a nonempty subset of $C$ has this two-view property.

Take evaluations of degree-$<r$ polynomials at $d$ distinct elements of $\mathbb F_{2^m}$. The root bound gives injectivity on any $r$ evaluations and counting gives surjectivity. Evaluation is binary linear in a fixed basis. Test membership using at most $N$ binary parity checks followed by one AND, with $O(N^2)$ wires. The label field plays no role in the coefficient field. The same indicator is the coefficient table of the Nisan–Wigderson polynomial used by Zhu–Ren. Their large arithmetic bounds concern the polynomial with a variable per slot and symbol. Here the input is one word. A high price of that very table is compatible with these small Boolean and NOF costs.

## B. A different obstruction at unrestricted placements

**Theorem B.** Fix $k\ge3$, $m\ge1$, and any Boolean $k$-table $f$ on $m$ bits per leg. There is one two-message Boolean table $G$ on at most $m+\lceil m/(k-2)\rceil$ bits per leg such that for every coefficient field and **all** placements $x$,
$$
 H(f;x)\le H(G;x)\le H(f;x)+\sum_{j=3}^k m_j\|x_1-x_j\|,
\quad \sum_{j=3}^k m_j=m.
$$
The same lower comparison holds for any quantity monotone under local linear maps. A nonzero table is understood in the two-sided display. The zero case uses $G=0$.

**Proof.** Divide the first symbol into chunks of lengths $m_j$ as evenly as possible. Append a register $z_j$ to leg $j$. Define $G$ to be the product of the two predicates
$$
 f(z_3\cdots z_k,x_2,\ldots,x_k),\qquad [x_1=z_3\cdots z_k].
$$
These omit legs 1 and 2 respectively. Summing out each extra register is a local linear operation and exactly one register tuple survives, in every characteristic. Conversely, on the support of the equality predicate the first predicate equals $f(x)$. Prepare $f$ together with an independent equality wire for each chunk, and project locally at site 1 to the matching values. This gives the upper bound. Free padding uses fixed extra bits or unused inputs. For a sign encoding over a field of characteristic different from two one can instead use the sign of $f(z,\ldots)\oplus\langle x_1,z\rangle_{\mathbb F_2}$. Local summation then gives the first-leg Walsh transform of the sign table, invertible since the Walsh matrix squares to $2^m I$. This last observation asserts only the lower comparison.

The factor at the largest leg can be kept explicit under regularization. Lift $k-2$ copies together and group like legs. With $m$ bits per extra register this gives a two-bit predicate on $(k-1)m$ bits per leg whose indicator price is at least $(k-2)H(f;x)$ everywhere. Thus after normalization by bits per leg it retains at least $(k-2)/(k-1)$ of every original value. Here the copies mean the product of the indicators. This result allows a changed format. It does not replace the fixed-format statement.

## C. The natural-property test and the gate accounting

At two sites at unit distance a nonzero matrix has price $\log_2\operatorname{rank}_K$ by rank factorization and invertible reduction to a diagonal block. For a random $N=dm$-bit Boolean table over $\mathbb F_2$, every balanced flattening is a uniform $n\times n$ binary matrix, $n=2^{N/2}$. For $1\le t\le n$,
$$
 \Pr[\exists\text{ equipartition with rank}\le n-t]\le
 4\binom d r 2^{-t^2}.
$$
There are at most $4\cdot2^{t(n-t)}$ dimension-$t$ subspaces by counting ordered bases and using $\prod_{j=1}^t(1-2^{-j})\ge1/4$ (take the first two factors and use $1-\sum_{j\ge3}2^{-j}$ on the tail). A fixed such space lies in the kernel with probability $2^{-nt}$. Union bounds suffice. For $t=\lceil\sqrt{d+N+2}\rceil\le n$ the exception probability is at most $2^{-N}$. Enumerating all cuts and row reducing is polynomial in the truth-table length. This certifies constructivity and largeness for this particular test, while Theorem A rules out usefulness even against $\mathrm{AC}^0[2]$. To cover every sufficiently large length fix $d=4$, pin the last $N\bmod4$ bits to zero, and use the test at length $4\lfloor N/4\rfloor$. A uniform table restricts to a uniform table, and the easy witness may ignore the pinned bits. No assertion is made about polynomial-time computation of general Euclidean prices, their full distribution, or a cryptographic assumption. See [Razborov–Rudich](https://www.sciencedirect.com/science/article/pii/S002200009791494X) for the three criteria.

For Boolean indicators the map $e_i\otimes e_j\mapsto [i=j]e_i$ at each site realizes entrywise multiplication. Hence $H(f\land g)\le H(f)+H(g)$. With $W>0$ write $\phi=2^{H/W}$ and $\phi(0)=0$. Ordinary addition is a restriction of direct sum, so $\phi(f\lor g)\le\phi(f)+\phi(g)+\phi(f)\phi(g)$ by $f+g-fg$. The false step is charging a whole cylinder as though it were a local factor, or charging reused subcomputations only once when expanding a product. The inequalities themselves survive. A separate monotone example is $\bigvee_{i=1}^m x_i y_i$. Its two-party matrix is $J-D^{\otimes m}$ with $D=\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$. Invertibility gives rank at least $2^m-1$, and the zero row gives equality in every field. This saturates the iterated OR accounting $\phi+1\le2^m$ for $m$ rank-one terms.

There really is a failure of a **max-plus** gate rule. Across two sites take two equality tests on independent $m$-bit chunks of each party. Each input matrix is an identity tensored with an all-ones matrix in one order or the other, of rank $2^m$. Their AND is the identity of rank $2^{2m}$. The output exceeds the larger input price by $m$, ruling out a uniform additive constant. For a DAG the valid additive bound can count the same input subcircuit twice. For instance use the same nonzero test $h$ in $h\land h$. The recurrence gives $2H(h)$ although the actual table equals $h$. This illustrates the accounting issue without claiming a general circuit impossibility.

For a nonzero indicator $T$ in characteristic different from two, $S=J-2T$ and $T=(J-S)/2$ imply $|H(S)-H(T)|\le W$. Indeed both $\phi$ values are at least one by restriction to a nonzero scalar, and each is at most one plus the other. In characteristic two the sign table is identically one. Indicator tables retain the preceding rank statements. Over $\mathbb Z/M\mathbb Z$ signs coincide iff $M\mid2$, and recovering arbitrary indicators by division by two requires odd $M$. Reduction to a residue field is a separate operation. No spectral theorem over a ring with zero divisors is used. In characteristic two the formal permanent equals the determinant coefficient by coefficient and has division-free polynomial-size circuits by [Berkowitz](https://www.sciencedirect.com/science/article/pii/0020019084900188). For $M>2$ the transposition monomial already separates the two formal polynomials for order at least two. This resolves the apparent permanent gap in the proposed target.
