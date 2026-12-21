---
name: number_theory/liu_2026_number_theory_notes/erdos_757
title: Theorem 1 of Liu's Five ninths for Sidon subsets of (4,5)-sets
desc: |
  Liu claims the optimal Sidon proportion is $5/9$ in finite real sets
  where every four points determine at least five positive distances.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Peilin Liu, *Five ninths for Sidon subsets of $(4,5)$-sets*,
JSP-000621,
[[number_theory/liu_2026_number_theory_notes/_index|number-theory-notes]],
[version 3](https://github.com/peilinliu66-dev/number-theory-notes/blob/408ba48498f5bb07c29dd7352c6378887fac37f5/JSP-000621.pdf)
of 15 December
2026, p. 1, Theorem 1. The statement agrees with p. 1 of
[version 1](https://github.com/peilinliu66-dev/number-theory-notes/blob/db012ce289bc6803402d1827601ba7cb976285fb/JSP-000621.pdf)
of 14 December.
Liu credits OpenAI Codex with assistance on the paper and Dot on the
[Lean development](https://github.com/peilinliu66-dev/number-theory-notes/tree/13a5f699f19ba3d0d8a31c215eca3cff9426f656/Erdos757).
The paper gives no license. The Lean directory's LICENSE gives Apache 2.0,
read 2026-12-20. No file is held here.

**Statement.** Suppose $A$ is a finite set of real numbers and each of its
four-element subsets determines at least five distinct positive distances.
Let $h(A)$ be the largest size of a subset whose sums of unordered pairs,
including repeated elements, are all distinct. Liu claims
$h(A)\ge5|A|/9$ for every such $A$ and that no larger coefficient works.

**Proof pointer.** The paper bounds the number of points needed to meet
every nonconstant three-term arithmetic progression. Their complement
is Sidon by the four-point condition. The argument uses the reduction of
Ma and Tang and a class of triple systems from Open Problems Lab.
[[additive_bases/an_2026_sharp_sidon_proportion_erdos_problem_757/theorem_1|An]]
identifies an exception in version 1, Lemma 10 (p. 20). In version 3 the
lemma retains the possibility that the degree-three point is the center
of the five-edge configuration $F$. Section 14.1 (p. 33) compares ranks
to exclude it in the application.

For sharpness, Section 16 (pp. 39–40) uses the
[anonymous construction](https://erdosproblemaday.com/submission/7bkzb8).
Successive affine copies of an eleven-point set share two points. The
claimed maxima $7+5K$ on $11+9K$ points give the upper bound in the limit.

**Formalization.** In `OPL/Liu757/Final.lean`, `Liu757.five_ninths` states
admissibility at $5/9$ and `Liu757.erdos_757` gives that value for the
supremum. The file credits Christopher Gilson and Open Problems Lab for the
upper bound and the transfer from progressions to real sets.

**Bears on.** This gives the constant asked for in
[[../wiki/problems/additive_bases/E0757/_index|Problem 757]].

**Read status.** Claims checked on 2026-12-20 against both printed
statements, `OPL/Erdos757/Statement.lean` and the final Lean declarations.
The passages on the exception and sharpness were read without verifying
the proof or replaying Lean.
