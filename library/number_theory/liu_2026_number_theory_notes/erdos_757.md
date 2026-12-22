---
name: number_theory/liu_2026_number_theory_notes/erdos_757
title: Theorem 1 of Liu's Five ninths for Sidon subsets of (4,5)-sets
desc: |
  Liu proves that the optimal Sidon proportion is $5/9$ in finite real
  sets where every four points determine at least five positive distances.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.** Peilin Liu, *Five ninths for Sidon subsets of $(4,5)$-sets*,
JSP-000621,
[[number_theory/liu_2026_number_theory_notes/_index|number-theory-notes]],
[version 3](https://github.com/peilinliu66-dev/number-theory-notes/blob/408ba48498f5bb07c29dd7352c6378887fac37f5/JSP-000621.pdf)
of 15 December 2026, p. 1, Theorem 1. The statement agrees with p. 1 of
[version 1](https://github.com/peilinliu66-dev/number-theory-notes/blob/db012ce289bc6803402d1827601ba7cb976285fb/JSP-000621.pdf)
of 14 December.
Liu credits OpenAI Codex with assistance on the paper and Dot on the
[Lean development](https://github.com/peilinliu66-dev/number-theory-notes/tree/13a5f699f19ba3d0d8a31c215eca3cff9426f656/Erdos757).
The paper gives no license. The Lean directory's LICENSE gives Apache 2.0,
read 2026-12-20. No file is held here.

**Statement.** Suppose $A$ is a finite set of real numbers and each of its
four-element subsets determines at least five distinct positive distances.
Let $h(A)$ be the largest size of a subset whose sums of unordered pairs,
including repeated elements, are all distinct. Then $h(A)\ge5|A|/9$
for every such $A$, and no larger coefficient works.

**Lower bound.** Let $\tau$ be the minimum size of a set meeting every
nonconstant three-term progression in $A$. A collision of sums on four
distinct points repeats two distances, impossible under the hypothesis.
Every remaining nontrivial collision is a progression with its middle
point doubled. Thus $h(A)=|A|-\tau$.

Theorem 2 on p. 2 concerns a linear triple system on $n>0$ points,
including isolates. Distinct edges meet at most once. Each nonempty
family $J$ of edges must use at least $|J|+2$ points. The two forbidden
configurations, with each string denoting a triple, are

$$
F=\{h01,h23,h45,024,135\},\qquad
Q=\{601,712,623,734,645,750\}.
$$

Under these hypotheses $9\tau\le4n-2$. Progressions are linear because
two on four points would violate the distance condition. They have
distinct middles, and the two extremes of any family cannot be middles.
This proves the bound on points used. All 54 assignments of distinct
middles to $F$ and all 95 for $Q$ force equal points or a four-point
sum collision. Thus $9h(A)\ge5n+2$ for $n>0$. The empty set is Sidon.
Liu credits the reduction and first exclusion to Ma and Tang and the
second exclusion and class of triple systems to Open Problems Lab.

**Transversal proof.** Sections 2–15 use induction on the total number
of points and edges and keep track of minimum covers containing specified
points. The argument builds on Ouahchi's two-edge test and the matching,
exceptional edges and configurations in the notes cited as [4] and [5].
For the exterior rank formula (12.1), assign a distinct indeterminate
to each ordinary incidence. A matching gives a unique monomial in
the corresponding minor. After omitting columns $X$ the maximum row
deficiency is

$$
d=\max_J\bigl(|J|-|V(J)\setminus X|\bigr),
$$

including the empty family. Adding $d$ common dummy neighbors permits a
full matching by
[[set_systems/hall_1935_representatives_subsets/theorem_1|Hall's Theorem 1]].
Removing them leaves at most $d$ unmatched rows, and a maximizing family
forces at least that many. Thus the image rank of $X$ is $|X|-d$.
The indeterminates concern this auxiliary matrix alone.

**The center exception.**
[[additive_bases/an_2026_sharp_sidon_proportion_erdos_problem_757/theorem_1|An]]
identifies an exception in version 1, Lemma 10 (p. 20). Deleting the
center of $F$ leaves two disjoint triples. In version 3, Lemma 10
(pp. 20–21) assumes the setting of Lemma 9, a degree-three point $v$
of the distinguished triple $T$ and an edge $vxy$ with $x,y$ of degree
two. After unmarking $T$ the ordinary triples must contain an $F$
centered at $v$. In §14.1 (p. 33) such a copy at $z$ would force
$P_0\cup P_3=P_1\cup P_2$ for the terminal pairs. The right side has
rank three in the original exterior, whereas the union of all four
pairs has rank at least four.

**Sharpness.** Section 16 (pp. 39–40) verifies the
[anonymous construction](https://erdosproblemaday.com/submission/7bkzb8).
Take $O=\{0,49,75,83,98,101,117,119,121,159,269\}$ and
$\phi(x)=101+18x/269$. In $A_K=\bigcup_{j=0}^K\phi^j(O)$ consecutive
copies share exactly two points. Applying $u(x)=251x-27169$ conjugates
$\phi$ to multiplication by $18/269$. In a nontrivial sum equality
shift the least level to zero. Reduction modulo 269 forces the highest
level to occur at least twice. The second level, if present, is at
most five by the size of the terms. The denominator bound $269^5$ for
the first two levels and $200000\cdot269^5<10^{18}$ force any third
level below 18. The distance test at depth 18 therefore suffices for
every $K$.

The 171 repetitions at depth 18 are exactly the nine progressions per
copy, with no four-point collision. Record which of $0,269$ and their
images $101,119$ are chosen. In the order neither, first, second, both,
the initial output maxima are $(6,7,7,7)$. Each transition adds five
to every entry. Consequently for all integers $K\ge0$,

$$
\frac{h(A_K)}{|A_K|}=\frac{7+5K}{11+9K}
=\frac59+\frac{8}{9(11+9K)}.
$$

The ratios approach $5/9$ from above. Restricting the first sufficiently
large example to $n$ points gives ratio at most $5/9+48/(9n)$ for
$n>11$.

**Finite checks.** The
[[../wiki/problems/additive_bases/E0757/claims/evidence/verify/whole_claim/_index|reviewer's checker]]
uses elimination modulo 1009 for the two configurations. The bound
$2(\sqrt6)^6=432$ on every minor, including with an extra row for
a forbidden relation, preserves the rational ranks. The independent
tests also cover degree inventories, block covers, cubic contacts,
overlaps, partitions and mergers. For sharpness they use exact rational
distances and enumerate all $2^{11}$ seed subsets. Liu's
[program](https://github.com/peilinliu66-dev/number-theory-notes/blob/408ba48498f5bb07c29dd7352c6378887fac37f5/verify_621.py)
was read as text only.

**Formalization.** In `OPL/Liu757/Final.lean`, `Liu757.five_ninths` states
admissibility at $5/9$ and `Liu757.erdos_757` gives that value for the
supremum. The file credits Christopher Gilson and Open Problems Lab for the
upper bound and the transfer from progressions to real sets.

**Bears on.** This gives the constant asked for in
[[../wiki/problems/additive_bases/E0757/_index|Problem 757]].

**Read status.** Proof verified for both directions of version 3,
including Theorem 2 and the finite checks, by the
[[../wiki/problems/additive_bases/E0757/claims/evidence/verify/whole_claim/report|independent review]]
and
[[../wiki/problems/additive_bases/E0757/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026. The review covers pp. 1–41 apart from the
acknowledgement on p. 40. Hall's definitions and theorem were checked
at statement depth. The version 1 statement,
`OPL/Erdos757/Statement.lean` and the final Lean declarations were
read on 20 December 2026 without independent verification.
