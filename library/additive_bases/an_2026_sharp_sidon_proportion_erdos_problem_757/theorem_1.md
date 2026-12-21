---
name: additive_bases/an_2026_sharp_sidon_proportion_erdos_problem_757/theorem_1
title: An's Theorem 1 on the sharp Sidon proportion
desc: |
  An claims $9h(A)\ge5|A|$ for every real $(4,5)$-set, with infimum
  $5/9$ for the ratio over nonempty sets.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[additive_bases/an_2026_sharp_sidon_proportion_erdos_problem_757/_index|Xiru An]],
15 December 2026, p. 1, Theorem 1.

**Statement.** Let $A$ be a finite subset of the reals in which every four
points determine at least five different positive distances. Write $h(A)$
for the maximum size of a subset whose unordered two-term sums, including
doubles, are distinct. An claims $9h(A)\ge5|A|$ and
$\inf_{A\ne\varnothing}h(A)/|A|=5/9$ over this class of sets.

**Proof pointer.** Page 1 reduces the lower bound to meeting all
three-term progressions with at most $4|A|/9$ points. Sections 2–4
address the case missed by Lemma 10 in version 1 of
[[number_theory/liu_2026_number_theory_notes/erdos_757|Liu's paper]].
In the configuration with triples $h01,h23,h45,024,135$, deleting $h$
leaves two disjoint triples. An uses a degree estimate in place of the
connectivity assertion. Section 5 (p. 6) calls on the induction in the
Lean certificate and on the upper bound formalized by Christopher Gilson
and Open Problems Lab. The formalization also builds on developments by
Pan Arabica Systems and Amin Ouahchi.

**Bears on.** [[../wiki/problems/additive_bases/E0757/_index|Problem 757]]
asks for the universal proportion on real sets. The theorem covers that
class without claiming Liu's stronger bound for abstract triple systems.

**Read status.** Claims checked on 2026-12-20 against the print and
`OPL/Erdos757/Statement.lean` and `JSP621/Solution.lean`. The argument on
pp. 1–2 and 6 was read without verifying the induction or replaying Lean.
