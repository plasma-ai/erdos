---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_949
title: The regular-cardinal case of Erdős problem 949
desc: |
  Claims that in every rational vector space of regular uncountable
  cardinality, each sum-free set misses both a set of full cardinality
  and its sumset, including doubles.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Cinna Davis,
[*The regular-cardinal case of Erdős problem 949*](https://github.com/1337isnot1337/solved-conjectures/blob/377bb76f2fd2fef9aa74ccda8efddd31226bf196/research/bounty-continuation-2026-11-21/erdos949/regular-cardinal.md),
opening theorem of `regular-cardinal.md` in the
[[additive_combinatorics/davis_2026_solved_conjectures/_index|collection]].
The note has no byline. Davis committed it, and the collection's
`CITATION.cff` at that revision credits Davis and GPT-6.2 Astra.
The
[27 November 2026 merge](https://github.com/1337isnot1337/solved-conjectures/pull/952)
contains the note. The repository's `LICENSE` at that revision gives
the MIT license (read 2026-12-20).

**Statement.** Let $G$ be a vector space over $\mathbb Q$ of regular
uncountable cardinality $\kappa$. For every $S\subseteq G$ disjoint
from $S+S$, the note claims there is an $A\subseteq G$ of size $\kappa$
with $(A\cup(A+A))\cap S=\varnothing$. Both sums allow repetitions.

**Proof pointer.** Assuming all such $A$ are small, the note takes a
maximal one to find a small subspace whose every coset meets $S$.
Regularity controls the failures of midpoint closure on cosets. Comparing
slopes on a rational line would then split the positive integers into
two sum-free classes, contradicting Schur's theorem already on $1$ to $5$.

**Read status.** Claims checked. The statement and proof steps on
midpoints, maximality and slopes were read on 2026-12-20. The proof was
not independently verified.

**Bears on.** Taking $G=\mathbb R$ would give an affirmative answer to
[[../wiki/problems/ramsey_theory/E0949/_index|Problem 949]] when the continuum
is regular.
