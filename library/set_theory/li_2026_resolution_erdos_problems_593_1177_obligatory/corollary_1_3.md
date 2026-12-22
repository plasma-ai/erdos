---
name: set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_3
title: "Corollary 1.3 (p. 2): the exact spectrum of a finite triple system is empty on the class B and every uncountable cardinal off it"
desc: |
  Li proves that the uncountable chromatic numbers of systems avoiding
  a finite triple system F form the empty class for F in B and the class
  of all uncountable cardinals otherwise.
created: 2026-10-08T17:21:21Z
updated: 2026-12-22T03:39:11Z
---

***

## Statement

**Setting** (pp. 2--3). A system is *exact-$\lambda$-chromatic* when its weak
chromatic number is $\lambda$; containment is injective and non-induced, and
$\mathfrak B$ is the class of
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_1|Theorem 1.1]].
For a finite triple system $F$ the class-valued exact spectrum is

$$
\operatorname{Spec}(F)=\{\lambda\in\mathrm{Card}:\lambda>\aleph_0\text{ and there is an exact-}\lambda\text{-chromatic }F\text{-free triple system}\}.
$$

**Corollary 1.3** (p. 2; restated and proved as Corollary 7.1, p. 20). For
every finite triple system $F$, $\operatorname{Spec}(F)=\varnothing$ when
$F\in\mathfrak B$, and $\operatorname{Spec}(F)=\{\lambda\in\mathrm{Card}:\lambda>\aleph_0\}$
when $F\notin\mathfrak B$.

So a finite triple system is either contained in every uncountably
chromatic triple system or avoided by triple systems of every uncountable
chromatic number.

## Proof pointer

Proof of Corollary 7.1 (p. 20). Isolated vertices are removed by Lemma 2.1.
If $F\in\mathfrak B$, $F$ is obligatory by Theorem 1.1. If
$F\notin\mathfrak B$, fix an uncountable $\lambda$ and follow the three cases
of Corollary 5.8: a nonlinear $F$ is omitted by the exact-$\lambda$ linear
system of
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_2|Theorem 1.2]];
an $F$ with no bridge selector is omitted by the lift
$\operatorname{Lift}(K_\lambda,\lambda)$; an $F$ with an odd Berge cycle of
length $m$ is omitted by $\operatorname{Lift}(A,\lambda)$ for an
exact-$\lambda$ graph $A$ with no odd cycle of length at most $m$. The lifts
have chromatic number exactly $\lambda$ by Theorem 3.2 (p. 5), and omission
is the bridge-trace theorem (Theorem 4.6, p. 8, with Remark 4.7, p. 9).

## Read depth

Proof verified in the
[[../wiki/problems/set_theory/E1177/claims/evidence/verify/whole_claim/_index|graded review for Problem 1177]]
with the intrinsic classification supplied by Petkov. The review
covers all three avoidance constructions, including singular targets.
It does not verify Li's proof of the intrinsic classification.

## Dependencies

[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_1|Theorem 1.1]]
and
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_2|Theorem 1.2]]
of the same paper. The reviewed deduction uses
[[set_theory/petkov_2026_classification_obligatory_triple_systems/is_obligatory_iff_isolated_reduction_intrinsic|Petkov's criterion]]
and Li's Proposition 5.4 to identify the obligatory systems.

[[set_theory/erdos_1966_chromatic_number_graphs_set_systems/theorem_7_4|Erdős and Hajnal, Theorem 7.4]],
provides the graph of order and chromatic number $\lambda$ for every
infinite $\lambda$, omitting all $C_{2j+1}$ with $1\le j\le i$ for
any fixed positive integer $i$. Theorem C of Erdős, Galvin and Hajnal
(1975, p. 428) has these same ranges. Li's Appendix A.2 calls the
restatement verbatim but gives $\lambda>\aleph_0$ and $0<j<i$.
Taking $i=s+1$ still excludes all odd lengths up to $m=2s+1$ for the
uncountable targets used here. The review checks the statements and
their use only.

**Source.** Eric Li, A Resolution of Erdős Problems 593 and 1177:
Obligatory Triple Systems and Exact Spectra, arXiv:2606.24882v1
(23 June 2026); the edition read is named on the
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/_index|source card]].

## Bears on

- [[../wiki/problems/set_theory/E1177/_index|Problem 1177]]: in the
  problem's notation, $F_G(\kappa)$ is nonempty exactly when
  $\kappa\in\operatorname{Spec}(G)$, so for uncountable $\kappa$ the
  dichotomy states that $F_G(\kappa)$ is nonempty for one uncountable
  $\kappa$ iff for all of them. That is the problem's third assertion, which
  the paper derives in
  [[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_4|Corollary 1.4]].
