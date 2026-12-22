---
name: diophantine_problems/guillabert_2026_erdos_problem_782_ii/evidence/verify/statement_fidelity/report
title: "Problem 782, part (ii) — statement fidelity"
desc: |
  Review for Problem 782. This proves the negative answer to the second
  question. It does not certify the first question.
created: 2026-12-22T03:00:28Z
updated: 2026-12-22T03:00:28Z
---

# Problem 782, part (ii) — statement fidelity

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the text on
2026-12-22 at 02:52 UTC. The subject was frozen at 02:51:25 UTC that day.
The registered target is `Erdos782.not_erdos_782_ii` (lines 43–45) with
`Erdos782.hilbertCube` (lines 30–31) in `Challenge.lean` from
`max-otc/crx-erdos-782`, registry PALOMAR-2026-12-09-000017-v2.
The issue is whether exclusion of one dimension answers the cube question
and supports both bounds in the claim.

The allowed and actual inputs were the frozen challenge, the mathematical
extract and the verification rules. The extract supplied these passages:

- `wiki/problems/diophantine_problems/E0782/_index.md`, lines 29–56,
  including both versions of the question.
- `wiki/problems/diophantine_problems/E0782/claims/2026_12_13_guillabert.md`,
  lines 38–40.
- `library/diophantine_problems/guillabert_2026_erdos_problem_782_ii/not_erdos_782_ii.md`,
  lines 19–22.

I had no role in preparing the subject. I read the fixed text in a fresh
context with no revisions, author explanations, prior judgments, solution
proofs or outside searches. I read the whole challenge, including its
separate part (i), to distinguish the registered assertion from its neighbor.
All checks here concern the mathematics of the registered type.

## Restatement

There exists a natural number $D$ such that for every integer $a$ and
every list of $D$ nonzero integers $b_1,\ldots,b_D$, there is some subset
$I\subseteq\{1,\ldots,D\}$ for which $a+\sum_{i\in I}b_i$ is not an integer
square. The forbidden dimension is independent of the base and generators.
The list may repeat an entry and may contain both signs.

## Weakest steps

1. **Negation and indexing.** The negation applies to the entire universal
   statement about $d$. In classical logic this gives one missing dimension
   $D$. For a fixed admissible list, failure of containment gives a nonsquare
   in the cube. Its membership witness is a finite subset of `Fin D`.
   Sending a binary vector to the indices carrying $1$ is a bijection onto
   these subsets, after shifting the indices by one. This includes the
   empty subset, so every cube in the squares must have a square base.
2. **One missing dimension.** Dimension zero works with $a=1$ and the
   empty list. Thus $D\ge1$. If a presentation with $d\ge D$ worked,
   restricting to its first $D$ coordinates and setting every other
   coefficient to zero would give a forbidden presentation. Nonzero
   generators survive this restriction. Hence all admissible dimensions
   are at most $D-1$. Conversely a finite dimension bound excludes the
   next dimension.
3. **Cardinality.** A cube is the image of the $2^d$ subsets, hence has
   at most $2^d\le2^{D-1}$ distinct vertices. If a list contains zeros,
   deleting them preserves its image, so this same bound holds for the
   number of vertices even then. If the vertices are integer squares, the
   base and each generator are automatically integral by the empty and
   singleton choices.

## Strongest attack

The question itself gives no nonzero condition. If size counted formal
coordinates including zeros, the base $1$ and arbitrarily many zero
generators would give unbounded dimension with the single vertex $1$.
That reading really would contradict an unqualified dimension bound. The
claim explicitly counts nonzero generators, and zero padding cannot enlarge
the set in the question.

I also tested whether equal or opposite generators evade the bound. The
list $(24,24)$ at base $1$ gives $\{1,25,49\}$, as does $(24,-24)$ at
base $25$. Both presentations are allowed. Subset sums can coincide, but
restriction to fewer indices still works. More generally, complementing
each negative coordinate replaces it by its positive absolute value and
adds the original negative generator to the base. The same vertex set then
contains the $d+1$ strictly increasing prefix sums from the new base for a
nonzero list. Thus large nonzero dimension and large cardinality cannot
diverge even with repetitions and cancellation.

## Checklist

- **Quantifiers and scope.** Match. The prohibition is uniform over every
  base and list at the missing dimension. There is no almost-everywhere
  exception. The zero-dimensional case cannot witness the negation.
- **Circularity.** Absent from the type. Nonvanishing restricts candidate
  lists inside the existential. There is no prior dimension bound,
  induction or termination hypothesis.
- **Model and conventions.** Match. `IsSquare` on the integers allows
  zero and the square of either sign. Restricting to positive squares or
  requiring distinct vertices only narrows this class. Membership in a
  set forgets multiplicity, while the subsets still distinguish indices.
- **Finite and statistical overreach.** Absent. The examples test collisions,
  and the restriction and counting arguments apply to arbitrary lists.
  No averaging, probability or density heuristic enters.
- **Uniformity.** Match. Neither the dimension nor the cardinality bound
  depends on the magnitudes of the vertices or the generators.
- **Extremal conclusions.** The bounds concern the number of nonzero
  coordinates and the number of distinct vertices respectively. No least
  forbidden dimension, sharp bound or equality with $2^d$ is asserted.
- **Consequences and composition.** Both claimed bounds follow as above.
  Both versions of the question use the same cube formula. The change to
  the common difference concerns only quasi-progressions.
- **Computation.** Inapplicable. The exact subset count needs no numerical
  routine, interval enclosure or experimental coverage.
- **Reproduction.** Inapplicable. There is no computational certificate,
  test harness or cached run in this comparison.
- **Source and verdict fidelity.** The result and claim passages agree
  under the stated nonzero convention. No earlier verdict was supplied.

## Premises and limits

No local theorem or external result is needed for the comparison. I used
classical quantifier negation and the ordinary meanings of integer squares,
finite sums and sets. I did not check the source attribution, imported
definitions, proof terms, build or replay. The challenge has proof
placeholders. The unregistered `Erdos782.not_erdos_782_i` and any inference
to quasi-progressions lie outside this verdict.

## Verdict

**refutation-failed** for the statement fidelity of
`Erdos782.not_erdos_782_ii`. It gives the full negative answer about
arbitrarily large vertex sets and the claimed bound on dimension with
nonzero generators. Coverage of Problem 782 by this registered statement
is partial.
