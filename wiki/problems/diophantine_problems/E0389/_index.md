---
name: problems/diophantine_problems/E0389
title: Problem 389
desc: |
  Asks whether every $n\ge1$ has some $k$ for which $n(n+1)\cdots(n+k-1)$
  divides $(n+k)\cdots(n+2k-1)$.
tags:
- Number theory
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:40:53Z
---

# Problem 389

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0389/claims/_index|claims/]]: The 1 claim page of Problem 389. The problem's standing derives from it.

***

**Statement.** Is it true that for every $n\geq 1$ there is a $k$ such that

$$
n(n+1)\cdots(n+k-1)\mid (n+k)\cdots (n+2k-1)?
$$

**Status.** Claimed. The
[[problems/diophantine_problems/E0389/claims/2026_12_12_elias|Lean submission credited to Elias]]
claims an affirmative answer for every $n\ge1$.

**Source.** [erdosproblems.com/389](https://www.erdosproblems.com/389), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #389,
https://www.erdosproblems.com/389.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/389.lean).
The
[Conjectures.io record](https://conjectures.io/results/fcadfefc-1bc3-42d7-8ef2-a8f94fdc6cd5)
reports verification on 12 December 2026 of a proof for the same target,
with $k\ge1$.

## Current assessment

The proof credited to Elias claims to obtain $k$ by finding blocks of
consecutive integers $m$ each dividing $\binom{2m}{m}$. Its
[[../library/diophantine_problems/elias_2026_erdos_problem_389/erdos_389|target]]
requires a positive length, so an empty product cannot answer the question.
Ben Carman's earlier construction for general $n$ assumes Schinzel's
Hypothesis H.

The records examined on 2026-12-20 were the Conjectures.io statement,
review and proof preview, Carman's registration and repository, and Yi Yu's
Zenodo abstracts. The complete Conjectures.io proof was unavailable.
Neither Lean development was rebuilt or replayed here.

## Known Results

The [[research/powerful_numbers_and_products/_index|factorial-valuation formulation]]
gives an exact test for each specified pair $(n,k)$ and checks witnesses
$(1,1),(2,5),(3,4)$. It provides no construction of $k$ for arbitrary $n$.
These finite checks are author-recorded by Plasma AI and do not resolve
the all-$n$ question.

The [[../library/diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/_index|Ulas source account]]
records a digit-sum criterion, infinitely many successful block lengths for
the problem's $n=2,3$, and reported witnesses through $n=21$. The paper's question
at index $n$ is this problem at index $n+1$. The source account follows the
relevant proofs but has no independent review; its numerical table was not
recomputed there.

[Carman's development](https://github.com/benthecarman/erdos-389-396-hypothesis-h)
credits Terence Tao with reducing this question to Problem 396. Carman
claims infinitely many $k$ for each $1\le n\le7$ and, under Schinzel's
Hypothesis H, for every $n\ge1$
([Palomar, 28 November 2026](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-28-000092&version=1)).
[Yi Yu](https://doi.org/10.5281/zenodo.24762814) claims a count of order
$X(\log\log X)^{r-3}/\log X$ for first-block endpoints $x\le X$ that are
products of $r$ distinct odd primes and work for both $n=2$ and $n=3$,
with $k=x-n+1$ in each case, for every fixed $r\ge3$.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/elias_2026_erdos_problem_389/_index|elias_2026_erdos_problem_389]]
- [[../library/diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/_index|ulas_2013_note_erdos_straus_erdos_graham]]
- [[../library/diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/table_2|ulas_2013_note_erdos_straus_erdos_graham / table_2]]
- [[../library/diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/theorem_2_1|ulas_2013_note_erdos_straus_erdos_graham / theorem_2_1]]
- [[../library/diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/theorem_2_2|ulas_2013_note_erdos_straus_erdos_graham / theorem_2_2]]
- [[../library/diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/theorem_2_7|ulas_2013_note_erdos_straus_erdos_graham / theorem_2_7]]
- [[../library/diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/theorem_a_1|ulas_2013_note_erdos_straus_erdos_graham / theorem_a_1]]

<!-- END problem library links -->
