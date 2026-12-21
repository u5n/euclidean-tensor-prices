# Stress tests and limits of the Boolean obstructions

## Quantifiers

| Result | What agrees | What can differ |
|---|---|---|
| [A](barriers.md) | One easy indicator attains the upper price at all half-depth placements in the fixed MDS format. | A predicate may reject the maximum and accept a smaller feature value. |
| [C](orbits.md) | One pair shares a single integral product change of basis fixing the constant tensor, including all signs and complements. | One table has a cheap protocol and the other restricts to an arbitrary communication problem. Both use enlarged blocks. |
| [D](orbits.md) | One linear-size monotone circuit shares its orbit with a whole family. | Every Boolean core occurs on a control slice of some member. The controls and first half of the core form one leg. |
| [E](density.md) and [E+](wide.md) | Almost every truth table agrees with one small parity circuit on the tuple of augmented row orbits, one independent orbit per allowed cut. | A single product map across all cuts is not asserted. Giving the test the positions of the private columns would reveal additional information. |

The two uses of a constant tensor are different. In (1) of C every local matrix fixes its own constant vector. In E one may mix an entire complementary block of input bits, but its all-ones row stays fixed. The positions of the small side are arbitrary. Since linear maps act on the index space, right multiplication of row lists corresponds to the transpose action if tensors are written with column coordinates.

## Attempts to disprove the transfer claims

1. **Bipartite rank traps.** Over $\mathbb F_2$ a sign tensor always loses its information. Over odd characteristic a complement can kill the constant eigenvector of a full-rank permutation perturbation. Thus a proof from the indicator rank alone would be inadequate for C or E. The inverse in C fixes constants, and E requires the extra row to be independent. A binary matrix with columns zero and the four columns of $J_4-I_4$ has augmented determinant of magnitude three. Its augmented rank is full over $\mathbb Q$ and $\mathbb F_2$ and deficient over $\mathbb F_3$. The finite test explicitly verifies this and the effect of appending a missing unit column.
2. **Two letters.** When each site is one bit, exhaustively testing all 16 binary matrices leaves just the two permutations as invertible maps fixing the all-ones vector. An indicator shear can still merge two labels into a wildcard, at the expense of changing that vector. On the three-letter alphabet the spare coordinate in C permits simultaneous preservation. For two hidden binary letters, even the system of two tag slots and arbitrary rectangle sources fails to produce the identity over $\mathbb F_2$ with a constant-preserving target row.
3. **Two messages versus two bits.** In the explicit certificate below the transcript convention is important. A local output after reading a transcript is a different model. The three-bit upper bound on $H$ in this example sends the two bits of the first input from a different speaker, then the first player announces the output. On $G$ the two visible predicates give the exact two-bit upper bound. Each of the three blocks is essential, so no one-bit transcript suffices.
4. **Restriction versus a change of basis.** Setting $b=0,c=1$ in D makes the easy table zero and the transformed table arbitrary. This is a direct counterexample to commuting a pin operation through an unknown local map. In E the permitted pins act on the side on which the map is the identity. No bound on the complexity of computing the invariant is needed.
5. **Dependencies in E+.** When the outside word $z$ repeats, the survival events of different hidden words are mutually exclusive. Treating all full-string indicators in a row as independent would be wrong. The even moment is taken on outside words. For collisions in multiple columns the all-survive probability is bounded above by the product. The exhaustive $4^8$ small-map test checks the three distinct intersection sizes. The numerical 14-bit trial uses smaller slack than the sufficient asymptotic bound.

## A concrete separation with no asymptotic constant

Use the 64-bit truth mask `0xdda1494c73cf256d` for $f$ on three symbols in $\{0,1,2,3\}$, with entry $(x,y,z)$ stored at bit $16x+4y+z$, least significant first. In each possible first-speaker view there are 16 rows indexed by the two seen symbols. The row is the four-bit output vector as the hidden symbol varies. The first transcript bit selects whole rows. If the same speaker finishes, every row assigned to this branch is constant. If another speaker finishes, for each value of the one symbol they share, the rows assigned to this branch must all coincide. Thus a branch can cover at most the sum of the largest row multiplicities in the four fibers of that shared symbol.

| First hidden symbol | Constant rows | Sum for first visible symbol shared | Sum for second visible symbol shared |
|---|---:|---:|---:|
| $x$ | 2 | 5 | 6 |
| $y$ | 1 | 5 | 6 |
| $z$ | 1 | 6 | 4 |

Even allowing the second speaker to depend on the first bit, two branches cover at most 12 of 16 rows. The transcript cost of $f$ is therefore exactly three. The two-trit realization of C has the same cost on $H$ by restriction and the upper bound above. Its other member costs exactly two. The example is small enough for complete row and orbit checks over the integers, including signs. It illustrates C without relying on the random-table lower bound.

## Reproducibility

[check.py](check.py) also invokes [orbit_checks.py](orbit_checks.py) and [density_checks.py](density_checks.py). All comparisons are exact. The augmented matrix checker takes a minor invertible modulo two, tests the remaining possible prime divisors, and reduces the gcd using new minors. The largest explicit bit-cut witness in the [recorded run](run.log) used seed 1 after testing seed 0. It has support 246 and all 19,321 rows through four bits have private columns. It is a finite example, not a uniform generator for the existential statement. The independent column lemma and the linear actions in C and D have [Lean counterparts](../04_lean/README.md).
