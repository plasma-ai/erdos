---
name: additive_bases/geneson_2026_deletion_thresholds_exponential_examples_complete_sequences/theorem_1
title: "Theorem 1: deletion thresholds exist exactly for m at most 1"
desc: |
  For $0\le m<n$, a nondecreasing integer sequence whose completeness
  survives every removal of $m$ terms and is destroyed by every removal
  of $n$ terms exists exactly when $m$ is $0$ or $1$.
created: 2026-09-28T03:20:00Z
updated: 2026-12-22T02:19:40Z
---

***

**Source.** J. Geneson, *Deletion thresholds and exponential examples for
complete sequences*, arXiv:2609.25107v1 (20 September 2026); Theorem 1 on
p. 1, the exclusion of $m\ge2$ in Section 2 (pp. 3--5) from the
central-interval Theorem 2 (p. 3, proved in Section 4, pp. 6--11) and
Lemma 3 (p. 3), the constructions in Section 3 (pp. 5--6). The artifact is
identified on the
[[additive_bases/geneson_2026_deletion_thresholds_exponential_examples_complete_sequences/_index|source card]].

**Read depth.** Proof verified for Theorem 1. The
[[../wiki/problems/additive_bases/E0348/claims/evidence/verify/whole_claim/report|review of 22 December 2026 UTC]]
checks Theorem 2, Lemmas 3 and 4, Proposition 5, the reduction to
positive terms and both constructions, including the two initial ones
in the Fibonacci sequence.

## Statement

Completeness is eventual and indexed (p. 1): $A=(a_i)_{i\ge1}$ is complete
when all large enough integers are sums of finitely many terms taken at
distinct indices; equal values at different indices are different
occurrences, and deleting means removing one occurrence. For integers
$0\le m<n$, a nondecreasing integer sequence can retain completeness
after deleting any $m$ occurrences yet lose it after deleting any $n$
occurrences exactly when $m\le1$.

The two constructions: the powers of $2$ for $m=0$, and the Fibonacci
sequence with two initial ones for $m=1$, the latter by results of Brown
and of Graham that the paper cites and re-verifies in Section 3.

## Proof pointer

The exclusion of $m\ge2$ (Section 2) is deduced from Theorem 2
(central-interval): if a nondecreasing positive integer sequence $B$
has $[T,\infty)\subseteq FS(B)$ for an integer $T\ge1$ and its prefix
slack $\delta_j=S_j-b_{j+1}$ tends to infinity, then
$[T,S_N-T]\subseteq FS(b_1,\ldots,b_N)$ for every sufficiently large $N$,
the two omitted end intervals having bounded length; and from Lemma 3: a
sequence that remains complete after every single deletion has prefix
slack tending to infinity, and still after any fixed finite deletion. If
a sequence has these central intervals and every single deletion destroys
its completeness, then for each bound $C$ some pair of occurrences, chosen
depending on $C$, can be removed so that, beyond any given point, a run of
more than $C$ consecutive integers is missing from the subset sums
(Lemma 4, p. 4). Suppose every pair deletion preserves completeness and
a finite deletion of total $C$ leaves a complete sequence. If no further
deletion preserves completeness, apply Lemma 4 to the remaining sequence.
Restoring the original deleted terms shifts sums by at most $C$, leaving
arbitrarily late gaps after the pair deletion alone. This contradiction
proves the extension step in Proposition 5.

## Dependencies

Section 3 proves the interval criterion attributed to Brown and the
Fibonacci deletion result attributed to Graham directly. The paper also
gives its own proof of Lemma 3, whose unbounded case it credits to a
partial report.

## Bears on

- [[../wiki/problems/additive_bases/E0348/_index|Problem 348]]: the classification the
  problem asks for, read in the eventual-completeness sense the problem's
  wording ("complete sequence", "remains complete") carries; the paper
  contrasts van Doorn's exclusion of $m\ge2$ under the requirement that
  every positive integer be represented, recorded in the erdosproblems.com
  discussion of the problem.
