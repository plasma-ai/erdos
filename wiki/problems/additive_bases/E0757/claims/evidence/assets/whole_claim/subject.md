# Problem 757

Frozen on 22 December 2026 at 04:35:35 UTC. The proof consumes no
native L-claim.

## wiki/problems/additive_bases/E0757/_index.md (lines 26–29)

**Statement.** Let $A\subset \mathbb{R}$ be a set of size $n$ such that every
subset $B\subseteq A$ with $\lvert B\rvert =4$ has $\lvert B-B\rvert\geq 11$.
Find the best constant $c>0$ such that $A$ must always contain a Sidon set of
size $\geq cn$.

## wiki/problems/additive_bases/E0757/claims/2026_12_14_liu.md (lines 36–40)

**Claim.** Peilin Liu claims $c=5/9$ in
[[problems/additive_bases/E0757/_index|Problem 757]]. Every four points of
the input set must determine at least five positive distances, equivalent
to at least eleven signed differences including zero. The guarantee counts
all sums of unordered pairs in the Sidon subset, including doubles.

## Written subject

Peilin Liu, [Five ninths for Sidon subsets of (4, 5)-sets](https://github.com/peilinliu66-dev/number-theory-notes/blob/408ba48498f5bb07c29dd7352c6378887fac37f5/JSP-000621.pdf),
version 3, 15 December 2026. `liu3.pdf` gives the full paper with
the acknowledgement omitted on p. 40. Both directions of Theorem 1
are in scope. Every positive distance gives two signed differences and
zero contributes one more. This applies to every four-element subset.
Sets of fewer than four points are included in the question.

- The reduction in §1, the exclusions F and Q, the transversal estimate
  of Theorem 2 and its proof in §§2–15 are part of the subject. These
  include the scope of Lemma 10 for a cubic point, the five-edge centre case
  and the generic rank deductions. The reference to a formal version
  at [7] supplies no premise here.
- The subject includes the anonymous construction as given in §16, all
  distance and sum restrictions, the finite level cutoff, state recurrence
  and passage to the optimal constant. The earlier sources [1]–[6] are
  credited in the manuscript. The proofs are those of this edition.
- `verify_621.py.txt` is an inert copy of [verify_621.py](https://github.com/peilinliu66-dev/number-theory-notes/blob/408ba48498f5bb07c29dd7352c6378887fac37f5/verify_621.py)
  at the same revision. Page 40 specifies Python 3.10 or later with the
  standard library. The program requires assertions. Its entry point
  uses `relation_test` for the 54 and 95 middle assignments, `upper` for
  the sharpness calculations, `blocks_test` and `fourteen` for the block
  cases, `cubic` for contact patterns, `intersections` for overlaps, `eight`
  for partitions and `seven` for the merger. The subject includes the
  match between enumerated cases and the mathematical obligations.
  Printed strings are part of the source. No execution evidence
  accompanies it.

## Matching premise

`hall.pdf` is Philip Hall, [On Representatives of Subsets](https://doi.org/10.1112/jlms/s1-10.37.26),
1935, pp. 26–30, Theorem 1 on p. 27, from
`library/set_systems/hall_1935_representatives_subsets/`.
A finite indexed family admits distinct representatives exactly when
every subfamily's union contains at least as many elements as there
are indices in that subfamily. For capacities use distinct slots.
For §12 take the maximum deficiency d over row subsets including the
empty set, with deficiency equal to rows minus available neighbors.
Adjoining d common dummy neighbors permits a full matching by Hall.
Discarding dummy assignments loses at most d and a maximizing row
subset forces at least d losses in the original graph. The resulting
rank identity (12.1) and its uses remain in scope.
