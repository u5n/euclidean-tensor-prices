# E+ · All bit cuts up to a logarithmic gap from half

The distance argument in [E](density.md) gives a quadratic wire count. Allowing polynomial size and depth four removes its entropy threshold. This extends the obstruction from sets of size $0.1N$ to sets of size $N/2-O(\log N)$. There is no restriction to a predetermined partition of the bits.

**Theorem E+.** For all sufficiently large $N$ put
$$
 s=\left\lfloor\frac{N-\lceil\log_2 N\rceil-18}{2}\right\rfloor .
$$
There exists a nonuniform polynomial-size depth-at-most-four $\mathrm{AC}^0[2]$ table $G$ such that for **every** $S\subseteq[N]$ with $|S|\le s$, the matrix $G_S$ contains every unit column and a zero column. The columns selected may depend on $S$. In addition, for *any one prescribed* set $B$ of at most $s+6$ bits one can require that projection of the support to $[N]\setminus B$ is injective.

Consequently this single $G$ has the same joint observation of [E](density.md) as at least a $1-2^{-\Omega(2^{N-s})}$ fraction of all functions on $N$ bits. This includes every two-site price at all these cuts, arbitrary pinning and placement of the bits in $S$ with the others together, and arbitrary postprocessing of the observed classes. For a prescribed NOF partition with two players' hidden blocks of combined size at most $s+6$, choose their union as $B$. The same $G$ then has a two-bit protocol. This works in particular for every prescribed equal-block partition with at least five players at large $N$. The choice of witness may depend on the specified two speakers. The observation includes all bit sets up to the threshold regardless of that choice.

The proof below uses limited independence only to prove existence of an easy witness. The basic moment method is classical, as are binary linear projections and finite random lookup tables. No explicit hard function or circuit lower bound is claimed.

## 1. A finite distribution of small circuits

Write $t=2N$, $b=|B|$, and $z$ for the $N-b$ outside bits. Use a random table-valued mapping
$$
 Y:\{0,1\}^{N-b}\longrightarrow\{0,1\}^{s+6}
$$
whose outputs at any $2t$ distinct arguments are independent and uniform. It suffices to realize each sampled mapping by a polynomial-size circuit of depth three, using binary parity, AND, and parity again, with literals of either polarity.

Here is a construction. For each of $O(tN)$ positions choose a binary linear map of the outside bits into $h=\lceil\log_2(8t^2)\rceil$ bits. There is a fixed choice for which every set of at most $2t$ inputs is mapped injectively by at least one of the maps. Indeed a random map collides on any specified pair with probability $2^{-h}$. The probability of an internal collision on a fixed set is at most $\binom{2t}2 2^{-h}\le1/4$. There are at most $(2^{N-b}+1)^{2t}$ such sets, using repetitions and a padding symbol. Taking $4t(N+1)$ independent maps makes the union bound less than one.

For each map put independent uniform strings of length $s+6$ at all $2^h$ addresses, independently across maps. Let $Y$ be the bitwise sum modulo two of the selected strings. On any specified set, condition on all tables except one whose linear map is injective there. The remaining selected strings are independent and uniform. This proves the required property. Compute the address bits by parities, test each address by an AND, and XOR the selected address indicators having the corresponding table bit one. Complemented parity values can be obtained by including a constant one in a parity gate. All numbers of gates and wires are polynomial in $N$.

Accept $(z,x_B)$ exactly when
$$
 Y(z)=(x_B,0^{s+6-b}).
$$
Each equality check for one output bit can include the corresponding raw input bit and a constant at the last parity layer. A final AND suffices. At most one value of $x_B$ works at each $z$. Every individual string is accepted with probability $\pi=2^{-s-6}$. For up to $2t$ **distinct** full strings the probability of all being accepted is at most $\pi$ to the number of strings. If two outside projections coincide it is zero, and otherwise the events are independent.

## 2. Enough distinct occupied columns per row

Fix $S$, $u=|S|\le s$, and an assignment to $S$. There are $l=2^{N-u}$ entries in that row, with expected number of ones
$$
 \lambda=l\pi\ge2^{N-2s-6}\ge4096N .
$$
The number $X$ of ones in the row is a sum over **outside projections**, not over independent full strings. Exactly $2^{N-b-|S\setminus B|}$ outside assignments are consistent. Each contributes either zero or one, with success probability $2^{-(s+6-b+|S\cap B|)}$ by requiring the final zero bits and matching the fixed hidden bits. These indicators are $2t$-wise independent. Their total mean is $\lambda$, including when $S$ intersects $B$.

Compare with a fully independent sum $X'$ with the same marginals. The centered moments through degree $2t$ coincide by expansion. For $|\theta|\le1$,
$$
 \mathbb E e^{\theta(X'-\lambda)}
 \le \exp(\lambda(e^\theta-1-\theta))\le e^{\lambda\theta^2}.
$$
Average the estimates at $\theta=\pm\sqrt{t/\lambda}$ and use the nonnegative even terms of the hyperbolic cosine. This gives
$$
 \mathbb E(X-\lambda)^{2t}
 \le(2t)!\,e^t(\lambda/t)^t,\qquad
 \Pr(X<\lambda/2)\le(16e\,t/\lambda)^t\le 2^{-4t}.
$$
The last step uses $t=2N$ and $e<3$.

## 3. Preventing collisions in all cuts at once

Call an occupied column bad for this row if another row in the same column is also occupied. Write $Z$ for their number. Selecting $t$ distinct bad columns and one extra occupied row in each exhibits $2t$ distinct full strings. The joint-probability upper bound in §1 applies even if some of their outside projections coincide. Therefore
$$
 \mathbb E\binom Zt
 \le\binom lt(2^u-1)^t\pi^{2t}
 \le\frac{(\lambda/64)^t}{t!}.
$$
If $Z\ge\lambda/2$, then $\binom Zt\ge(\lambda/4)^t/t!$ because $t\le\lambda/4$. Thus $\Pr(Z\ge\lambda/2)\le2^{-4t}$. Except on the two bad events, some occupied column in this row is unique to the row. It is the required unit column.

Summing over all sets and assignments costs at most $\sum_{u=0}^N\binom Nu2^u=3^N$. The total exception probability is at most $2\cdot3^N 2^{-4t}=o(1)$. Finally the expected size of the entire support is $2^{N-s}/64$. By Markov it is less than $2^{N-s}$ with probability at least $63/64$. This simultaneously leaves an empty column in every allowed cut. Hence one circuit has all the asserted properties. When both visible NOF checks pass, their two witnessing support elements agree outside $B$ and are consequently equal.

The unit columns and a zero column give an augmented unimodular minor. Apply §1 of E with the sharper minimum column count $2^{N-s}$ to get the density estimate. The proof uses the same observation model as E. In particular the arbitrary linear change on the side outside $S$ cannot be used after separating its bits into independently priced sites.

## 4. Boundary of the proof

A zero column plus every unit column already requires $l\ge2^u+1$. At a square balanced flattening this fails. More subtly, the present simultaneous tail estimates spend order $N$ expected entries per row, which is why they require a logarithmic gap between the two side sizes measured in bits. The proof supplies no necessity of that gap. The distance-based witness of E remains useful when preserving a very small wire count or many simultaneous choices of hidden blocks matters.
