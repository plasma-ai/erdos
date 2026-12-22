---
name: problems/diophantine_problems/E0124
title: Problem 124
desc: |
  For $3\le d_1<\cdots<d_r$ with $\sum_i 1/(d_i-1)\ge1$,
  labeled powers represent every nonnegative integer. With joint
  gcd one, they represent all sufficiently large integers after
  any fixed finite deletion.
tags:
- Number theory
- Base representations
- Complete sequences
status: solved
claim: proved
erdosproblems_label: open
parts:
- zero_cutoff
- positive_cutoff
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:43:40Z
---

# Problem 124

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0124/claims/_index|claims/]]: The 6 claim pages of Problem 124. The problem's standing derives from them.

***

**Statement.** For any $d\geq 1$ and $k\geq 0$ let $P(d,k)$ be the set of
integers which are the sum of distinct powers $d^i$ with $i\geq k$. Let $3\leq
d_1<d_2<\cdots <d_r$ be integers such that

$$
\sum_{1\leq i\leq r}\frac{1}{d_r-1}\geq 1.
$$

Can all sufficiently large integers be written as a sum of the shape $\sum_i
c_ia_i$ where $c_i\in \{0,1\}$ and $a_i\in P(d_i,0)$?

If we further have $\mathrm{gcd}(d_1,\ldots,d_r)=1$ then, for any $k\geq 1$, can
all sufficiently large integers be written as a sum of the shape $\sum_i c_ia_i$
where $c_i\in \{0,1\}$ and $a_i\in P(d_i,k)$?

**Statement (modified).** For any $d\geq 1$ and $k\geq 0$ let $P(d,k)$ be the
set of integers which are the sum of distinct powers $d^i$ with $i\geq k$. Let
$3\leq d_1<d_2<\cdots <d_r$ be integers such that

$$
\sum_{1\leq i\leq r}\frac{1}{d_i-1}\geq 1.
$$

Can all sufficiently large integers be written as a sum of the shape $\sum_i
c_ia_i$ where $c_i\in \{0,1\}$ and $a_i\in P(d_i,0)$?

If we further have $\mathrm{gcd}(d_1,\ldots,d_r)=1$ then, for any $k\geq 1$, can
all sufficiently large integers be written as a sum of the shape $\sum_i c_ia_i$
where $c_i\in \{0,1\}$ and $a_i\in P(d_i,k)$?

**Notes.** As printed, the condition is $\sum_{1\le i\le r}1/(d_r-1)\ge1$, that
is $r/(d_r-1)\ge1$. Since $d_r\ge d_1+r-1\ge r+2$, no admissible tuple satisfies
it, and, read as Bloom's catalog words it, both questions hold vacuously. The
misprint entered with erdosproblems.com's rewrite of 1 December 2025. The
earlier text asked a single question under $\sum_{1\le i\le k}1/(d_i-1)\ge1$.
The rewrite renamed $k$ to $r$ and added the gcd-conditioned second question,
after Aristotle's proof of the earlier statement (thread posts of 29 and 30
November 2025). The erdosproblems.com commentary, [BEGL96] and the
formal-conjectures statement all read the condition as $\sum_i1/(d_i-1)\ge1$,
and a thread post of 13 May 2026 points out the misprint. The change replaces
$d_r$ by $d_i$ in the summand.

**Status.** Solved. Both answers are yes for the modified Statement.
[[problems/diophantine_problems/E0124/claims/2025_11_29_alexeev|Aristotle's argument posted by Boris Alexeev]]
gives every nonnegative integer at cutoff zero.
[[problems/diophantine_problems/E0124/claims/2026_12_12_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
prove that with gcd one every fixed positive cutoff still allows
all sufficiently large integers.

**Source.** [erdosproblems.com/124](https://www.erdosproblems.com/124), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #124,
https://www.erdosproblems.com/124.

**References.**

- [BEGL96] Burr, S. A. and Erdős, P. and Graham, R. L. and Li, W. Wen-Ching,
  Complete sequences of sets of integer powers. Acta Arith. (1996), 133-138.
- [Er97] Erdős, Paul, Problems in number theory. New Zealand J. Math. (1997),
  155-160.
- [Er97e] Erdős, Paul, Some of my favourite unsolved problems. Math. Japon.
  (1997), 527-537.
- [Me04] Melfi, Giuseppe, On certain positive integer sequences. Riv. Mat. Univ.
  Parma (7) (2004), 253-260.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/124.lean).
The Lean submission credited to
[Elias](https://conjectures.io/results/1d135701-6935-4607-853d-8f4d1301e859)
targets `erdos124.ne_zero`. The statement file also points to
[Gupta's power-block variants](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000019&version=1),
including the case of a set containing $3$ with gcd one and reciprocal sum
greater than $3/2$.

## Current assessment

The modified sum uses $d_i-1$ in each denominator. Both answers
include the boundary case where the sum equals one. Powers are
labeled by row and exponent, so $3^2$ and $9^1$, for example, can
both be used. An unused row has coefficient zero.

At cutoff zero the sum of all powers already offered in increasing
order is always at least the next power minus one. Thus the subset
sums cover a growing interval starting at zero. This works even for
repeated bases at least two and needs no gcd hypothesis.

A positive cutoff can remove that initial interval. If the bases
share a divisor greater than one, it divides every remaining power.
For joint gcd one,
[[../library/diophantine_problems/howe_et_al_2026_sums_distinct_powers_after_finite_deletion/theorem_1|Howe, Huffman, Kohlmeyer and Kruer's Theorem 1]]
uses Fourier estimates to find a long interval of consecutive
subset sums beyond any fixed finite deletion. The estimates leave
enough overlap for successive translates by all larger powers to
extend the interval indefinitely. The threshold may depend on the
bases and the deletion. The separate
[[problems/diophantine_problems/E0124/claims/2026_12_12_elias|submission by Elias]]
also claims the positive-cutoff result.

## Known Results

Burr, Erdős, Graham and Li
([[problems/diophantine_problems/E0124/claims/1996_01_01_burr_erdos_graham_li|claim page]],
accepted, refereed) give the largest integer that is not a sum of distinct
powers with positive exponent from $\{3,4,7\}$, $\{3,5,7,13\}$,
$\{3,6,7,13,21\}$ and $\{3,4,5\}$, which answers the second question at
$k=1$ for those four tuples; the erdosproblems.com remark that they proved the
conjecture for $\{3,4,7\}$ covers only $k=1$. Bergelson and Simmons
([[problems/diophantine_problems/E0124/claims/2015_07_08_bergelson_simmons|claim page]],
accepted, refereed) prove that the powers of four disjoint sets of bases,
three with reciprocal sums at least $1$ and one with gcd $1$, form a strongly
complete set, which answers the second question for every $k$ at every tuple
containing such sets; Fan's Theorem 1.5
([[problems/diophantine_problems/E0124/claims/2026_09_09_fan|claim page]],
claimed, an arXiv preprint) does the same with two parts beside the gcd part,
for sets of bases no two of which are powers of one integer. A post on the
erdosproblems.com thread of 23 September 2026 cites these two results as
settling the second question when the reciprocal sum exceeds $2$ or $3$.
The partition hypotheses matter. The
[[../library/diophantine_problems/elias_2026_erdos_problem_124_ne_zero/erdos124_ne_zero|Lean target]]
and
[[../library/diophantine_problems/howe_et_al_2026_sums_distinct_powers_after_finite_deletion/theorem_1|Theorem 1 of the written manuscript]]
impose no such partition.

The formal-conjectures statement file, at its
[commit of 2026-09-18](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/124.lean),
reads the condition with $d_i$ and states the first question as
`erdos124.zero`, marked `research solved` and credited to Alexeev and
Aristotle, the second as `erdos124.ne_zero`, open, and the $\{3,4,7\}$ case
at $k=1$ as `erdos124.ne_zero_three_four_seven`, marked solved and credited
to [BEGL96]; none of the three carries a formal proof. Its
`erdos124.converse`, with a formal proof in an outside repository, is
Pomerance's observation recorded in [BEGL96] that $\sum_i1/(d_i-1)\ge1$ is
necessary for both questions, and its `erdos124.melfi_construction` is
Melfi's construction [Me04] of infinite sets of bases with arbitrarily small
reciprocal sum whose power sums still cover every large integer; neither
settles an instance of either question, so neither has a claim page. The
necessity of the gcd condition in the second question is immediate.

## Progress

The Problem 354 research folder's
[[research/erdos_354/connections|connections page]] records that nothing in the
reconstructed Problem 354 proofs transfers to this problem; Fan's Theorem 1.5 is
not reconstructed there.

## Completeness at cutoff zero

The following is the gap argument in Aristotle's proof, posted by
Boris Alexeev. Plasma AI wrote the
[[problems/diophantine_problems/E0124/claims/2025_11_29_alexeev|deduction]]
from that proof. Begin at exponent zero in every row. If the next
powers are $y_i$ and their minimum is $m$, the sum of the powers
already offered is

$$
S=\sum_i\frac{y_i-1}{d_i-1}
 \ge(m-1)\sum_i\frac1{d_i-1}\ge m-1.
$$

Offer one label of value $m$, breaking ties by row index, and
advance that row. Initially the empty sum covers $[0,0]$. If the
earlier powers cover $[0,S]$, the new label also gives $[m,m+S]$.
These intervals meet or are adjacent in the integers. The total
grows by at least one per step. Grouping the selected powers by row
gives the required digits.

For a prescribed positive cutoff, the analogous task is to start
an interval after the deletion.
[[../library/diophantine_problems/burr_1996_complete_sequences_sets_integer_powers/_index|Burr and collaborators' Theorem 1]]
selects a complete finite subset from an infinite positive-density
base set. The partition results above require extra hypotheses.
The finite-deletion theorem applies to the prescribed tuple
itself.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/burr_1996_complete_sequences_sets_integer_powers/_index|burr_1996_complete_sequences_sets_integer_powers]]
- [[../library/diophantine_problems/elias_2026_erdos_problem_124_ne_zero/_index|elias_2026_erdos_problem_124_ne_zero]]
- [[../library/diophantine_problems/howe_et_al_2026_sums_distinct_powers_after_finite_deletion/_index|howe_et_al_2026_sums_distinct_powers_after_finite_deletion]]
- [[../library/diophantine_problems/howe_et_al_2026_sums_distinct_powers_after_finite_deletion/theorem_1|howe_et_al_2026_sums_distinct_powers_after_finite_deletion / theorem_1]]
- [[../library/diophantine_problems/melfi_2004_certain_positive_integer_sequences/_index|melfi_2004_certain_positive_integer_sequences]]
- [[../library/diophantine_problems/melfi_2004_certain_positive_integer_sequences/proposition_1|melfi_2004_certain_positive_integer_sequences / proposition_1]]

<!-- END problem library links -->
