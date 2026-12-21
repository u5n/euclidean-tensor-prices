# From the geometric test to formal circuits

Let $Z_{r,q}$ have one slot at each vertex of the $r\times r$ grid and one variable per assignment of $q$-ary labels to the incident edges of a slot. Sum over edge labelings the product of the selected variables. Write $B_F(r,q)$ for its degree-$r^2$ component border circuit size with binary $+,-,\times$ and free affine inputs, in the sense of [OpenAI, Paths, trees and grids, §§2–4](https://github.com/openai/math/tree/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026). Work in the algebraic closure when taking coefficient closures. Bounds apply also to exact formal circuits. No Boolean circuit interpretation is assumed.

## 1. The direct calculation

**Corollary G1.** Assuming the finite-dimensional Euclidean price theorem with closed sublevels as stated in the cited grid paper, over every field, uniformly for large $r$ and $\log_2 q\ge C r^2\sqrt{\ln r}\ln\ln r$,
$$
 \log_2(1+B_F(r,q))\ge c(\log_2 q)\,r/\sqrt{\ln r}.
$$
In particular, with $w=\log_2 n$, for large $n$,
$$
 \log_2(1+B_F(n,n))\ge c\,\frac{w^{3/2}}{(\ln w)^{3/4}\sqrt{\ln\ln w}}.       \tag{6}
$$
The threshold in this calculation is absolute. The [grid optimization](limits.md) proves optimality within the two specified all-cuts tests. The model permits the position of every edge end to vary independently.

**Proof.** Put $d=r^2$. The slot coefficient tensor has one independent equality label per edge, with price $wT$ where now $w=\log_2 q$. A circuit of size $s$ gives a sum indexed by oriented balanced cuts with rank across that cut at most $R=C_0(s+1)(d+1)^2$ per summand. Here is the gate argument of OpenAI Lemma 4.2. Store homogeneous parts through degree $d$ by convolution. In the output component start a reverse sweep with multiplier one. Combine all incoming multipliers at a gate before processing it. Above degree $2d/3$ distribute across sums and at a product descend to the higher-degree input, multiplying the current multiplier by its sibling. Fix a tie order even at a square gate. A retained factor has degree in $(d/3,2d/3]$. Each gate contributes at most one product. Extract one variable per slot. For each choice of the slots from the retained factor, its contribution is an outer product with the complementary coefficient array. Grouping by this choice gives the asserted bound. The coefficient map is linear so a border circuit gives membership in the closure of such sums.

If $\log_2 R\le wh$, each grouped term can be prepared by placing the two sides of its rank factorization at the two optimizing hubs, sharing a rank label and shipping the output legs. Its price is at most $wT-wD_A(h)$. The direct sum at the output sites followed by local addition has price at most
$$
 wT+W\log_2\left(\sum_A 2^{-wD_A(h)/W}\right)
$$
by the spectral sum rule, also [Zhou v3, Lemma 3.10](https://arxiv.org/abs/2611.38525v3). Omit zero terms. The bound is independent of the approximant and passes to the closure by closed sublevels. Equation (5) in the geometric proof, allowing two orientations, makes this strictly less than $wT$. Therefore $\log_2 R>wh$. Subtract $O(\log d)$ and use $h=c r/\sqrt{\ln r}$.

For (6) take the side in the direct-sum part of Theorem G(3) with $q=n$. Fix exterior edges to the first label and force unused vertices to their prescribed entry. This projects $Z_{n,n}$ to $Z_{r,n}$ with a unique extension. Before substitution extract degree $n^2$ by convolution. The subsequent substitution and reading degree $r^2$ is linear on the original coefficient space. This gives the border projection with overhead $O((s+1)(n^2+1)^2)$. The loss in log size is $O(\log n)$, absorbed by (6).

**Where $1/12$ came from.** In OpenAI Lemma 3.2, orthogonal edge directions give score $\sqrt{|\partial A|}$. A balanced grid cut has $\Omega(r)$ boundary edges, with a row cut showing this order can occur. Their uniform sufficient condition $d\le w^{1/3}$ uses the coarse single-term saving $\Omega(w/m)$ even for boundary one against a selector of order $d\sqrt{\log d}$. With $d=r^2$ this gives $r\le w^{1/6}$ and $\sqrt r=w^{1/12}$ at that choice. This power is a sufficient-parameter choice, not an embedding theorem. Equations (3)–(5) use the mean-zero inverse Laplacian, an independent edge component and the boundary-size count to replace both losses. In particular (6) implies $n^{\Omega((\log n)^c)}$ for every fixed $c<1/2$. It does not remove the logarithms at $c=1/2$.

## 2. A stronger indirect consequence, including characteristic two

**Corollary G2.** Take [OpenAI, Hamiltonian cycle and permanent, Theorem 1.1](https://github.com/openai/math/tree/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026) as an external input. For every characteristic $\chi$, every field of that characteristic, every sufficiently large $r$ depending on $\chi$, and **every $q\ge2$**,
$$
 \ln(1+B_F(r,q))\ge c\,(\ln r)^2/(\ln\ln r)^2 .               \tag{7}
$$
Here $c>0$ is absolute. This is a projection consequence. It supplies no new Hamiltonian-cycle lower bound. The permanent projection in [Brand et al., Lemma 25](https://arxiv.org/abs/2602.11975) applies in all characteristics, but its use with the permanent lower bound in [Le Blanc, §1.2](https://hexagonmath.org/2612.02579v1) excludes characteristic two.

**Projection certificate.** We give an explicit binary-grid substitution. For order $a\ge2$ let $b_{t,i}$ be binary labels, $0\le t,i<a$. Impose exactly one 1 per row and column and $b_{0,0}=1$. Each row or column is a chain of local tables on incoming count, bit and outgoing count. Both counts are binary. Allow exactly $c_{\rm out}=c_{\rm in}+b$ in the integers. Fix the initial count to zero and final count to one. Thus every valid line has precisely one internal labeling. For every $t,i,j$ place the two-bit table on $b_{t,i},b_{t+1\bmod a,j}$ whose $(1,1)$ entry is $X_{ij}$ and whose other entries are one. Join repeated occurrences of a bit by a tree of ternary equality tables. All constraints have entries zero and one, apart from the indicated variables.

The admissible rows describe a list of all vertices starting at zero. Each directed one-cycle permutation has exactly one such listing, obtained by following successors from zero. The product of the tables is its monomial, with coefficient one. All auxiliary labels have a unique completion. In particular there is no division by the length of a cycle.

There are $2a^2$ count tables, one pin and $a^3$ transition tables. The $2a^2+1+2a^3$ bit sockets need at most that many equality tables. With the count wires this is a graph of maximum degree three on $O(a^3)$ vertices and edges. Embed its tensor contraction into a binary square grid as follows.

* Index graph vertices by $i=0,\ldots,V-1$ and put each at grid row $3i+1$, column 0. Assign its distinct ports to distinct rows among $3i,3i+1,3i+2$, using the vertical step in column 0 for the outer two.
* Give each graph edge its own column from 1 through $E$. Route from each port east on its dedicated row to that column. Join the two ends vertically. No two routes share a grid edge. A horizontal and a vertical route can pass through the same grid vertex.
* At bends and straight segments require equality along the route. At a crossing require equality separately on the two through routes. Insert the original table at each graph vertex, with indices in its assigned order. Pin every unused grid edge to zero at both ends. Each physical grid entry is now a scalar or a single variable. Every graph labeling has exactly one consistent routing. The side needed is at most $\max(3V,E+1)$.

Padding the square and excluding additional labels by zero entries gives the same projection for $r\ge C a^3$ and $q\ge2$. The checker independently constructs the port graph, verifies the routes and compares coefficients at small orders.

**Closure and size.** Start with an approximating grid circuit. First restrict the coefficient vector in degree $r^2$ to the two-label subalphabet and project every other grid variable to zero. Equivalently perform this homogeneous substitution directly at the affine inputs. Extract degree $r^2$ before substituting constants for the remaining binary table variables. The map from grid forms to the degree-$a$ output after substitution is linear, so the border limit maps correctly. For each original affine input, only its degree-zero and degree-one pieces are required before subsequent substitutions. Even if affine inputs are free in the grid model and only variables and constants are free for the Hamiltonian cycle theorem, each resulting affine form costs $O(a^2+1)$ binary arithmetic gates. The total cost is at most $(s+1)\operatorname{poly}(r)$ independently of $q$. Take $a=\lfloor(r/C)^{1/3}\rfloor$. In the external bound $\ln a=\frac13\ln r+O(1)$, and the overhead subtracts $O(\ln r)$ in log size. This proves (7).

**Uniform variant.** If one takes [Hexagon 2612.01884v2, Theorem 2](https://hexagonmath.org/2612.01884v2) as an additional input, exactly the same substitution yields
$\ln(1+B_F(r,q))=\Omega((\ln r)^{3/2}/(\ln\ln r)^{1/4})$
for $q\ge2$ with an absolute threshold across fields. This improves the rate of (6) on the diagonal through a different witness. The all-cuts ceiling in Theorem G concerns the grid's own incidence geometry and is consistent with this indirect improvement.

## 3. Scope of the comparison

Equation (7) uses the stronger, characteristic-dependent external theorem whose displayed quantitative rate is [outside the published Lean scope](https://github.com/openai/math/blob/main/lean/docs/379.md). Equation (6) follows from finite-dimensional pricing without that Hamiltonian-cycle input. The two routes have different dependencies. The sharper **quantitative rate** in (7) and the new **optimization claim** in Theorem G should be evaluated separately. Neither identifies the optimal circuit size of the binary grid. No improvement to a general VP versus VNP separation is inferred merely from changing its witness.
