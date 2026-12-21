---
name: problems/diophantine_problems/E0124
title: Problem 124
desc: |
  Asks whether, for integers $3\le d_1<\cdots<d_r$ with $\sum_i 1/(d_i-1)\ge1$,
  every large integer is a sum of one number from each $P(d_i,0)$, the set of
  sums of distinct powers of $d_i$.
tags:
- Number theory
- Base representations
- Complete sequences
status: claimed
claim: proved
parts:
- zero_cutoff
- positive_cutoff
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:40:53Z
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

**Status.** Claimed. Alexeev posted a claimed affirmative answer at cutoff
zero. Elias and, separately, Howe, Huffman, Kohlmeyer and Kruer claim an
affirmative answer for every positive cutoff with the gcd condition.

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

The modified Statement uses the reciprocal sum over the individual bases.
For cutoff zero,
[[problems/diophantine_problems/E0124/claims/2025_11_29_alexeev|Alexeev]]
posted a Lean proof found by Aristotle from Harmonic. It claims that every
nonnegative integer can be represented without a gcd assumption.

For each positive cutoff, both
[[problems/diophantine_problems/E0124/claims/2026_12_12_elias|Elias]]
and
[[problems/diophantine_problems/E0124/claims/2026_12_12_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
claim eventual coverage with gcd one, even when the reciprocal sum is
exactly one. The latter argument seeks a long interval of subset sums
after deleting the low powers. Its translates by successive larger powers
would then cover every sufficiently large integer.

The records examined on 2026-12-20 include the formal-conjectures file,
the Conjectures.io target, review and proof preview, and the authors'
source for the written theorem. The general proofs have not been
independently reviewed or replayed here.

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

For the modified reciprocal-sum condition, the cutoff-zero question has a
direct author proof. Sort all labelled powers $d_i^j$, $j\ge0$, into a
nondecreasing list; equal numerical powers from different bases are separately
allowed. For a coin value $x>1$, let $m_i$ be least with $d_i^{m_i}\ge x$. The
sum of coins strictly below $x$ is

$$
\sum_i\frac{d_i^{m_i}-1}{d_i-1}
 \ge(x-1)\sum_i\frac1{d_i-1}\ge x-1.
$$

The first coin is one. Thus each next coin is at most one plus the sum $S$ of
its predecessors. If those predecessors cover $[0,S]$ by subset sums, the
intervals $[0,S]$ and $[x,x+S]$ meet or are adjacent, extending coverage to
$[0,S+x]$. Induction covers every nonnegative integer; grouping the coins by
base gives the requested form. This reconstructs the already claimed first part
and supplies no independent acceptance of the outside proof.

For cutoff $k\ge1$, deletion of the small coins removes the initial coverage
interval. Gcd one alone has not supplied a consecutive seed long enough for
this induction.
[[../library/diophantine_problems/burr_1996_complete_sequences_sets_integer_powers/_index|Burr
and collaborators' Theorem 1]] starts from an infinite positive-density base
set and selects a complete finite subset, not every prescribed tuple. The
partition results above require extra hypotheses. The two December claims
address the prescribed tuple directly.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/burr_1996_complete_sequences_sets_integer_powers/_index|burr_1996_complete_sequences_sets_integer_powers]]
- [[../library/diophantine_problems/elias_2026_erdos_problem_124_ne_zero/_index|elias_2026_erdos_problem_124_ne_zero]]
- [[../library/diophantine_problems/howe_et_al_2026_sums_distinct_powers_after_finite_deletion/_index|howe_et_al_2026_sums_distinct_powers_after_finite_deletion]]
- [[../library/diophantine_problems/melfi_2004_certain_positive_integer_sequences/_index|melfi_2004_certain_positive_integer_sequences]]
- [[../library/diophantine_problems/melfi_2004_certain_positive_integer_sequences/proposition_1|melfi_2004_certain_positive_integer_sequences / proposition_1]]

<!-- END problem library links -->
