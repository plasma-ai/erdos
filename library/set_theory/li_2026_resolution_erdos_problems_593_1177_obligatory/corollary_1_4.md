---
name: set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_4
title: "Corollary 1.4 (p. 2): the three assertions of Problem 1177 have truth values yes, no, yes"
desc: |
  Li proves the size bound and the transfer between uncountable
  chromatic numbers in Problem 1177 and gives two nonempty avoidance
  classes with empty intersection.
created: 2026-10-08T17:32:32Z
updated: 2026-12-22T03:39:11Z
---

***

## Statement

**Setting** (p. 3). For a finite triple system $G$ and a cardinal $\kappa$,
$F_G(\kappa)$ is the class of triple systems $H$ with $\chi(H)=\kappa$ (weak
chromatic number) and $G\not\hookrightarrow H$, containment injective and
non-induced.

**Corollary 1.4** (p. 2; restated and proved as Corollary 7.2,
pp. 20--21). The three assertions in the current formulation of
Problem 1177 have truth values yes, no and yes. Explicitly, for finite
triple systems:

- (1) if $F_G(\aleph_1)\neq\varnothing$, then it contains a system of
  cardinality at most $2^{2^{\aleph_0}}$;
- (2) there are finite $G,H$ with $F_G(\aleph_1)$ and $F_H(\aleph_1)$ both
  nonempty and $F_G(\aleph_1)\cap F_H(\aleph_1)=\varnothing$;
- (3) if $F_G(\kappa)\neq\varnothing$ for one uncountable $\kappa$, then
  $F_G(\lambda)\neq\varnothing$ for every uncountable $\lambda$.

For (2) one may take $G$ to be two triples sharing a pair and $H$ the loose
7-cycle $C_7^{(3)}$, the private-vertex expansion of the graph cycle $C_7$.

The 1999 booklet, item 7.94 (p. 14), asks the first two questions for
arbitrary uncountable chromatic number. For the first apply (3) to
obtain a witness at $\aleph_1$ and then apply (1). For the second,
disjointness at $\aleph_1$ alone would leave other cardinals open.
The proof of (2) rules out a common witness at every uncountable
chromatic number.

## Proof pointer

Proof of Corollary 7.2 (pp. 20--21). (1): a nonempty $F_G(\aleph_1)$ makes
$G$ non-obligatory, so $G\notin\mathfrak B$ by
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_1|Theorem 1.1]].
If $G$ is nonlinear, the system $L_{\aleph_1}$ of
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_2|Theorem 1.2]]
has at most $2^{2^{\aleph_0}}$ vertices; in the two linear cases the
witness is a lift over a graph on $\aleph_1$ vertices, with at most
$2^{\aleph_0}$ vertices. (2): with $T_0$ two triples sharing a pair, a
triple system is $T_0$-free iff it is linear, so $L_{\aleph_1}$ lies in
$F_{T_0}(\aleph_1)$; $C_7^{(3)}$ is omitted by $\operatorname{Lift}(A,\aleph_1)$
for an exact-$\aleph_1$ graph $A$ with no $C_7$; and Hajnal and Komjáth's
theorem that $C_n^{(3)}$ is linearly obligatory for $n\notin\{2,3,5\}$
(quoted by the paper, not proved there) puts $C_7^{(3)}$ in every
uncountably chromatic linear triple system, so the two classes are
disjoint. (3) is
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_3|Corollary 1.3]].

## Read depth

Proof verified for all three parts, their witnesses and the booklet
formulation in the
[[../wiki/problems/set_theory/E1177/claims/evidence/verify/whole_claim/_index|graded review for Problem 1177]].
The reviewed deduction uses Petkov's proof of the intrinsic criterion.
The cycle theorem was checked at statement level in Reiher's survey.

## Dependencies

[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_1|Theorem 1.1]],
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_2|Theorem 1.2]]
and
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/corollary_1_3|Corollary 1.3]]
of the same paper. The last step of (2) uses
[[graph_coloring/reiher_2024_graphs_large_girth/linearly_obligatory_cycles|Hajnal and Komjáth's theorem as stated by Reiher]],
§3.7, pp. 42–43. At $n=7$ it forces the entire expansion with fourteen
distinct vertices.

**Source.** Eric Li, A Resolution of Erdős Problems 593 and 1177:
Obligatory Triple Systems and Exact Spectra, arXiv:2606.24882v1
(23 June 2026); the edition read is named on the
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/_index|source card]].

## Bears on

- [[../wiki/problems/set_theory/E1177/_index|Problem 1177]]. The corollary
  answers the three assertions yes, no and yes. The claim page
  [[../wiki/problems/set_theory/E1177/claims/2026_06_23_li|Li's exact spectra]]
  records the scope of the written proof.
