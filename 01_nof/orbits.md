# C and D · Identical prices at every placement

**New obstruction to test.** The same-format comparisons below allow an arbitrary function of the observed invariants. No monotonicity of the decision rule is required. They apply to fixed input blocks. They do not identify the complexity of every tensor with a given price, and the hard NOF inputs obtained by counting are not explicit.

## The equivalence used here

Let $J$ denote the all-ones table. For Boolean tables $G,H$ of the same format, suppose
$$
 H=(U_1\otimes\cdots\otimes U_k)G,\qquad
 U_i\in {\rm GL}_{n_i}(\mathbb Z),\qquad U_i\mathbf 1=\mathbf1.       \tag{1}
$$
Here $n_i$ is the alphabet size, not its bit length. The two tables then have the same joint orbit of their indicator and constant tensors. The same matrices carry $aJ+bG$ to $aJ+bH$ for every scalar choice, including complement and signs. Both directions reduce over **every** field and every commutative ring with identity. Equality of any local-linear invariant follows wherever it is defined. In particular, by the local restriction property of the [Euclidean price theorem](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026), every compatible price at every placement agrees. This includes simultaneous observation of multiple fields, placements and encodings. No spectral theorem over general rings is assumed. If a leg contains several bits, arbitrary separate moves of those bits are outside (1) unless the matrices factor further.

### C. An arbitrary NOF problem as a restriction of a table equivalent to a two-bit problem

Take $k\ge3$ and any Boolean $f(x_1,\ldots,x_k)$ on $m$ bits per party. Split the first word into chunks $a_j$ of lengths $m_j$, $3\le j\le k$, as evenly as possible, skipping zero chunks. Give party $j$ with $m_j>0$ a tag in $S_j\cup\{*\}$ where $S_j$ is the alphabet of its chunk, of size $s_j=2^{m_j}$. Players 1 and 2 have no tag. The inputs are number-on-forehead (NOF) blocks and the output is determined by the blackboard transcript.

**Theorem C.** There are tables $G,H$ on these same enlarged blocks satisfying (1), with
$$
 \mathrm{D}_{\rm NOF}(G)\le2,\qquad H(x,*,\ldots,*)=f(x).
$$
The tag transform depends only on the chunk alphabet sizes. It works for every $f$ at once. Both tables fit into $n=m+\lceil m/(k-2)\rceil+1$ bits per block by zero extension. The second equality is a separate local restriction of each input alphabet. It preserves deterministic and public-coin protocols in the direction $\mathrm{cost}(f)\le\mathrm{cost}(H)$.

**Proof.** Start from $G(x,t)=f(x)\prod_j[t_j=a_j]$. One player checks whether all tags are legal and $f(t_3\cdots t_k,x_2,\ldots,x_k)=1$, ignoring skipped chunks. The other checks equality of all tags to the chunks of $x_1$. Each omits its own block. On a tag fiber write an arbitrary vector as $(v_0,v_1,\ldots,v_{s-1},v_*)$. The new coordinates are
$$
 w_0=v_*,\qquad w_i=v_i\ (1\le i<s),\qquad
 w_*=\sum_{i=0}^{s-1}v_i-(s-1)v_* .                            \tag{2}
$$
This map fixes the constant vector. Its integer inverse has $v_*=w_0$, $v_i=w_i$ for $1\le i<s$, and $v_0=w_*-\sum_{i=1}^{s-1}w_i+(s-1)w_0$. A legal unit vector $e_a$ goes to $e_*+[a\ne0]e_a$. Acting on every tag gives the Boolean table
$$
 H(x,t)=f(x)\prod_j[\,t_j=*\ \text{or}\ (t_j=a_j\ne0)\,].
$$
For padding extend the matrices by identity outside the specified local alphabets. Assign a zero entry to either table on any invalid block. Each visible predicate checks validity of all blocks it sees. This proves C.

**Tightness for a tag-only interface.** Suppose an arbitrary two-cylinder intersection with hidden blocks 1 and 2 is used, acting only on the tags to produce a designated slice. At fixed values of all other untagged inputs each source tag tuple gives a rectangle matrix in $x_1,x_2$. A slice after linear tag maps is a linear combination of at most $N=\prod_j|\mathrm{tag}_j|$ rank-one matrices. To realize the $q$ by $q$ identity, $q=2^m$, requires $N\ge q$. If each tag map fixes ones over $\mathbb F_2$, $N=q$ is impossible. All $q$ coefficients must be nonzero by rank, so their sum is zero because $q$ is even. The row sum must be one. Thus $N\ge q+1$. A single tag in (2) attains this bound. This argument allows the cylinders to depend on the target. It requires identity on untagged inputs and tag maps independent of the two hidden symbols. It claims no optimality for unrestricted local changes of basis.

**Bitwise indicator variant.** With no spare symbol, on each binary tag digit use $(v_0,v_1)\mapsto(v_0+v_1,v_1)$. The preimage has exactly one legal tag, so the resulting Boolean table restricts to $f$ on the all-zero tag. These maps are unimodular and factor over individual bits. Even if every bit is assigned its own site, all indicator prices agree. Here the constant vector changes. The simultaneous conclusion for signs uses (2) on grouped tags.

**Sharp local alphabet boundary for joint orbits.** Split *both* the data and the tags into digits before choosing sites. For each binary tag digit use (2) with $s=2$, a three-symbol leg. Thus C holds even when all data legs are individual bits and all tag legs are trits. The communication players still group their own data and tags. In the opposite direction, if every leg has alphabet size two, a simultaneous invertible map carrying $(J,G)$ to $(J,H)$ over $\mathbb F_2$ can only complement individual input bits. Indeed the equality on $J$ forces every local matrix to fix $(1,1)$, since the only nonzero scalar is one. The only two independent binary rows summing individually to one are $(1,0),(0,1)$ in either order. Input complements leave NOF costs unchanged under any grouping. The same argument applies to (1) by reduction. Thus three is the smallest maximum local alphabet size that permits the joint-orbit separation. This is an orbit statement. Equality of numerical prices alone need not imply orbit equivalence.

### Communication gap and a monotone variant

Use $R_{1/3}$ for worst-case public-coin NOF bit cost with error at most $1/3$ per input, output determined by the transcript. For $m\ge5$, there is a choice of $f$ with $R_{1/3}(f)>m-5$, for **every** $k\ge3$.

To see this set $q=2^m$, $N=q^k$. A complete depth-$c$ protocol tree has fewer than $2^c$ internal nodes, each with at most $k\,2^{q^{k-1}}$ choices of speaker and bit function, and $2^c$ binary leaf labels. Pad short paths. At $c=m-5$ the base-two logarithm of the number of trees is at most $N/16$, since $\lceil\log_2 k\rceil+1\le q^{k-1}$. Each tree agrees up to uniform error $1/3$ with at most $2^{H_2(1/3)N}$ truth tables by summing the binomial tail. Here $H_2(1/3)=\log_2 3-2/3<14/15<15/16$. Thus the union misses a $1-2^{-\Omega(N)}$ fraction. Fixing all coins of a successful randomized protocol to achieve at most its average uniform error would give one of these trees.

Combining with C gives one pair on the *same* $n$-bit format with costs $\le2$ and $>m-5$. For prescribed sufficiently large $n$, take $m=\lfloor (n-2)(k-2)/(k-1)\rfloor$ and pad. The gap is linear for fixed $k$ and approaches the elementary upper bound $n+1$ in ratio as $n,k\to\infty$. This upper bound comes from writing the first block and having its owner compute the answer. The result applies also when $k\ge\log_2 n$. The counting argument does not supply an explicit large-party lower bound.

**Both tables can be monotone.** Encode each data word and each active tag separately by distinct strings of one fixed Hamming weight, at the middle level of its own Boolean cube. For an alphabet of size $2^t$ or $2^t+1$, length $t+O(\log(t+2))$ suffices by $\binom l{\lfloor l/2\rfloor}\ge 2^l/(l+1)$. Fill any unused middle symbols by zero extension as in C. Extend each table to the full bit cube by these rules in order.

1. Give value one if any component is above its chosen weight.
2. Otherwise give value zero if any component is below its chosen weight.
3. On the product of middle levels use the padded table.

This is increasing in all bits. Comparable points within the product of middle levels are identical. Extend each local map by identity off its legal middle symbols. If any weight is off level, all fibers actually mixed by the maps are constant, so (1) still holds. On the middle levels the action is (2). Equalize lengths by adding ignored bits, using tensor products with identities. The first speaker sends two bits encoding the four possible states of its visible components, namely above, below with none above, all middle and accepting its local test, or all middle and rejecting it. The other speaker combines these with its own visible states and sends the answer. Thus $G$ costs at most three bits. The wildcard restriction using the chosen encodings recovers $f$ from $H$, and hence its communication lower bound. The block size is $m+\lceil m/(k-2)\rceil+O(\log(m+2))$ uniformly in $k$. Monotonicity here concerns the individual input bits of the functions. The measurement of their prices still uses grouped input alphabets.

**Explicit option for smaller $k$.** Take generalized inner product, $f(x)=\bigoplus_{j=1}^m\prod_{i=1}^k x_{ij}$. The classical [Babai–Nisan–Szegedy discrepancy argument](https://www.cs.toronto.edu/~toni/Courses/CommComplexity/Lectures/lecture7.pdf#page=6) gives the following sufficient bound. The $2^k$-th power of its uniform sign correlation with any cylinder intersection is at most $(1-2^{1-k})^m$. Indeed apply Cauchy–Schwarz successively in the variables other than block $i$, removing the factor independent of block $i$ and duplicating block $i$ in the remaining product. After all steps the sign exponent modulo two is $\sum_j\prod_i(x^0_{ij}\oplus x^1_{ij})$. Independence gives the stated bound. A deterministic protocol with $2^c$ leaves has correlation at most $2^c$ times the cylinder bound. Fixing coins gives correlation at least $1/3$ when the worst-case error is at most $1/3$. Thus the explicit $H$ needs at least $-m 2^{-k}\log_2(1-2^{1-k})-\log_2 3$ bits. This is an application of a known lower bound. The corresponding two-bit $G$ has small $\mathrm{AC}^0[2]$ circuits on ordinary binary inputs with a validity bit per tag. Its cheap communication comes from its visible inputs.

### D. One monotone circuit of linear size in the same orbit as a restriction-universal family

For $x,y\in\{0,1\}^m$ and two control bits $b,c$ define
$$
 A(x,y)=\bigvee_{i=1}^m(x_i\land y_i),\qquad
 G(b,c,x,y)=b\land(c\lor A(x,y)),\qquad
 H_f=G\lor(c\land f(x,y)).
$$
Keep $(b,c,x)$ together in one leg. The $y$ variables may be split into any nonempty blocks, even single bits.

**Theorem D.** For this **one** $G$ and every Boolean function $f$ on $2m$ bits, $H_f$ satisfies (1) using a change of basis only on the first leg. The table $H_f$ restricts to $f$ at $(b,c)=(0,1)$. If $f$ is increasing so is $H_f$. The fixed $G$ has a monotone binary formula of $2m+1$ gates. Every input of $G$ remains essential in every $H_f$.

**Proof.** The four blocks of rows of $G$ in control order $00,01,10,11$ are zero, zero, the rows of $A$, and copies of the all-ones row. Only the second block changes in $H_f$. The disjointness rows $1-A(x,\cdot)$ form an integer basis, since their matrix is a tensor power of $\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$, of determinant a unit. For each target row $f(x,\cdot)$ write its integer expansion in this basis. Add to the corresponding $01$ row the indicated linear combination of differences of the $11$ and $10$ rows. The update matrix is $I+N$ with $N^2=0$ because no target row serves as a source. Moreover $N\mathbf1=0$ by the differences, and the inverse is $I-N$. All controls and $x$ are in the same leg, so the operation is local. To see essentiality use $c=0$ for the data and $b$, and $b=1,A=0$ for $c$.

The family contains $2^{2^{2m}}$ different functions in one orbit. It includes at least $2^{\binom{2m}{m}}$ increasing functions, by choosing any values at the middle level, zero below and one above. A binary circuit of size $s$ on $n$ inputs has a description of $O((s+1)\log(n+s))$ bits by listing predecessor pairs, truth tables and the output. Consequently some increasing $H_f$ in this same orbit require $\Omega(2^{2m}/m^{3/2})$ general binary gates by the central binomial estimate, while some unrestricted ones require $\Omega(2^{2m}/m)$. For an explicit *monotone circuit* gap one may take $f$ from an existing lower bound, for example [Cavalar, Kumar and Rossman, Theorem 2.19 on the Harnik–Raz function](https://arxiv.org/abs/2012.03883), padding ignored variables when necessary. Restriction transfers that lower bound. No new explicit general-circuit lower bound is inferred.

**Implications for pricing.** Any sound lower-bound estimator using only invariants in (1) must assign the same estimate to the two tables, even if it uses arbitrary nonlinear postprocessing or jointly inspects all encodings. In C the output for $H$ is at most two deterministic bits, or three in the increasing variant. In D the entire family inherits the $2m+1$ ceiling. If such an estimator is also required to be nondecreasing on passing from $f$ to an extension $H_f$ with the displayed restriction, the ceiling transfers to every $f$ with this block partition. This last corollary has an extra hypothesis. An estimator allowed to inspect prices of arbitrary pinned subtables before applying its decision rule need not be invariant under (1). Pinning does not commute with the shear. In particular these results do not rule out a proof based on the original Boolean basis, a simulation of a specific network, or adaptive regrouping.

**Natural-proof boundary.** The full-orbit obstruction alone says nothing about largeness. Even D occupies a tiny fraction of all functions on $2m+2$ bits. The separate [constructive large property](barriers.md#c-the-natural-property-test-and-the-gate-accounting) is where a distribution estimate is available. The obstruction here is unconditional and uses no hardness assumption.
