---
name: problems/set_systems/E0624
title: Problem 624
desc: |
  Asks to prove that $H(n)-\log_2 n\to\infty$, where $H(n)$ is the least size
  such that some map from the subsets of an $n$-element set $X$ to $X$ sends the
  subsets of every set that large onto $X$.
tags:
- Combinatorics
status: claimed
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-11-25T11:43:50Z
---

# Problem 624

[[problems/set_systems/_index|..]]

[[problems/set_systems/E0624/claims/_index|claims/]]: The 1 claim page of Problem 624, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $X$ be a finite set of size $n$ and $H(n)$ be such that there
is a function $f:\{A : A\subseteq X\}\to X$ so that for every $Y\subseteq X$
with $\lvert Y\rvert \geq H(n)$ we have

$$
\{ f(A) : A\subseteq Y\}=X.
$$

Prove that

$$
H(n)-\log_2 n \to \infty.
$$

**Status.** Open. A pending Lean disproof by Howe, Huffman, Kohlmeyer and Kruer
([[problems/set_systems/E0624/claims/2026_11_13_howe_huffman_kohlmeyer_kruer|its claim page]])
claims that $H(n)-\log_2n$ does not tend to infinity, so the standing derived
from the claim pages is claimed.

**Source.** [erdosproblems.com/624](https://www.erdosproblems.com/624), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #624,
https://www.erdosproblems.com/624.

**References.**

- [ErHa68] Erdős, P. and Hajnal, A., On a combinatorial problem. Mat. Lapok
  (1968), 345-348.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/624.lean).

## Current assessment

The [[research/methods/finite_set_thresholds|cube-counting argument]] proves
$H(2^h)\ge h+1$ for $h\ge2$, and hence $H(n)>\log_2n$ for $n\ge3$.
It uses the unrestricted map in the Statement. The argument is
author-recorded, supplies only a unit gap on powers of two, and does not
prove the gap diverges. The source's outside-the-input map convention is
not silently identified with this one. No wider standing search is supplied.

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer's Lean proof, which,
as Conjectures.io's record states, its kernel verified on Lean `v4.35.0-rc2` and
Conjectures.io certified, claims $H(2^{100k})\le100k+1217$ for every $k\ge2000$,
so $H(n)-\log_2n$ stays at most $1217$ along an unbounded sequence and does not
tend to infinity. It is a pending full claim that the Statement is false, on
[[problems/set_systems/E0624/claims/2026_11_13_howe_huffman_kohlmeyer_kruer|its claim page]],
and the problem's standing is claimed. Like the Statement, the proof lets $f(A)$
be any element of $X$. Requiring $f(A)\in X\setminus A$, as the source does,
changes $H(n)$ by at most $1$ (an observation of this page: a map that works for
every set of size $m$, changed only where $f(A)\in A$, works under the
convention for every set of size $m+1$), so the claim, if true, also refutes the
conjecture as Erdős and Hajnal state it.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/set_systems/erdos_1968_egy_kombinatorikus_problemarol/_index|erdos_1968_egy_kombinatorikus_problemarol]]
- [[../library/set_systems/erdos_1968_egy_kombinatorikus_problemarol/conjecture_p346|erdos_1968_egy_kombinatorikus_problemarol / conjecture_p346]]
- [[../library/set_systems/erdos_1968_egy_kombinatorikus_problemarol/theorem_p345|erdos_1968_egy_kombinatorikus_problemarol / theorem_p345]]
- [[../library/set_systems/kunen_2013_impact_paul_erdos_set_theory/_index|kunen_2013_impact_paul_erdos_set_theory]]
- [[../library/set_systems/kunen_2013_impact_paul_erdos_set_theory/theorem_p359_free_set_lemma|kunen_2013_impact_paul_erdos_set_theory / theorem_p359_free_set_lemma]]
- [[../library/set_systems/kunen_2013_impact_paul_erdos_set_theory/theorem_p359_nowhere_dense|kunen_2013_impact_paul_erdos_set_theory / theorem_p359_nowhere_dense]]
- [[../library/set_systems/kunen_2013_impact_paul_erdos_set_theory/theorem_p360_erdos_hajnal_mate|kunen_2013_impact_paul_erdos_set_theory / theorem_p360_erdos_hajnal_mate]]
- [[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/_index|komjath_2025_erdos_hajnal_problem_list]]

<!-- END problem library links -->
