---
name: problems/group_theory/E1162
title: Problem 1162
desc: |
  Asks for an asymptotic formula for the number of subgroups of the symmetric
  group $S_n$, and for statistical results on their orders.
tags:
- Group theory
status: solved
claim: answered
parts:
- asymptotic_formula
- order_statistics
created: 2026-09-04T09:17:27Z
updated: 2026-12-07T21:56:24Z
---

# Problem 1162

[[problems/group_theory/_index|..]]

[[problems/group_theory/E1162/claims/_index|claims/]]: The 2 claim pages of Problem 1162, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Give an asymptotic formula for the number of subgroups of $S_n$.
Is there a statistical theorem on their order?

**Formulation.** Two questions: an asymptotic formula for the number $f(n)$ of
subgroups of $S_n$, and whether there is a statistical theorem on their orders.
The second does not say what would count. The problem is Erdős and Turán's, and
the statistical theorems of their program on symmetric groups are limit laws,
such as their law for the order of a random permutation; the second question is
read in that sense, as asking for a limit law for the order of a uniformly
random subgroup of $S_n$. Read as Bloom's catalog words it, any statistical
statement about the orders would answer it yes, among them Roney-Dougal and
Tracey's Theorem 6 (below), an unrefereed preprint result that would make the
question claimed.

**Status.** Solved, with the asymptotic formula read as a relative limit.
Plasma AI's separate Lean formalization, public since 2026-12-05, is an
accepted full claim
([[problems/group_theory/E1162/claims/2026_12_05_plasma_ai|its claim page]]):
it proves the count of the subgroups of $S_n$ as a relative limit against
Sarid's leading term, without his rate, and a Gaussian limit law for the order
of a uniformly random subgroup, the kind of law the Formulation reads the
second question as asking for. It is accepted on this corpus's rebuild,
Comparator check and kernel replay of the formalization and a graded
fresh-context statement review, as the claim page states. The count is Amir
Sarid's theorem. He submitted it on 2026-10-01 on the erdosproblems.com
proof-claims tab as a full proof, as a formula whose relative error decays
exponentially in $n$, with saddle-point and elementary expansions, and it is
pending on
[[problems/group_theory/E1162/claims/2026_10_01_sarid|its claim page]]; it
answers the first question but not the question on orders. Bloom's catalog
labeled the problem OPEN (page last edited 2026-01-23).

**Source.** [erdosproblems.com/1162](https://www.erdosproblems.com/1162),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1162,
https://www.erdosproblems.com/1162.

**References.**

- [Py93] Pyber, László, Asymptotic results for permutation groups. (1993),
  197-219.
- [RoTr25] C. Roney-Dougal and G. Tracey, Subgroups of symmetric groups:
  enumeration and asymptotic properties. arXiv:2503.05416 (2025).

**Formalization.** Plasma AI's separate Lean development
([[../library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/_index|card]])
states seven theorems from Mathlib alone and proves them: that $f(n)$ divided
by Sarid's leading term tends to $1$, a Gaussian limit law for $\log_2$ of the
order of a uniformly random subgroup, the concentration of $\log_2|H|/n$ at
$3/8$ given the count, and lower bounds that need no upper count. The card
holds this corpus's replay receipt for the seven theorems and a graded
statement review of their statements. Sarid's own Lean development,
linked from his claim page, takes outside results as hypotheses.

## Current assessment

The erdosproblems.com formulation (accessed 2026-09-04), a problem of Erdős and
Turán, asks for an asymptotic formula for the number $f(n)$ of subgroups of
$S_n$ and whether there is a statistical theorem on their orders. The
erdosproblems.com remarks record two results: Pyber [Py93] proved
$\log f(n)\asymp n^2$, and Roney-Dougal and Tracey [RoTr25] proved
$\log f(n)=(1/16+o(1))n^2$. erdosproblems.com prints $\log$ there, but the
paper's logarithms are to base $2$: its abstract states that $S_n$ has
$2^{n^2/16+o(n^2)}$ subgroups, that is $\log_2 f(n)=(1/16+o(1))n^2$, confirming
Pyber's 1993 conjecture; with the natural logarithm the constant would be
$(\log2)/16$. The library card is
[[../library/group_theory/roneydougal_2025_subgroups_symmetric_groups_enumeration_asymptotic_properties/_index|Roney-Dougal and Tracey 2025]].
Neither gives an asymptotic formula for $f(n)$ itself. On the second question
the same paper proves statistical theorems on a uniformly random subgroup of
$S_n$: for every $\nu<\tfrac12-\tfrac{\sqrt3}{4}$, almost every subgroup has a
Sylow $2$-subgroup of order at least $2^{\nu n}$ (Theorem 6); almost every
nilpotent subgroup is a $2$-group (Theorem 5); and for $n\equiv3\pmod4$ the
probability that a random subgroup is nilpotent stays bounded away from $1$
(Theorem 4). They bound the $2$-part of a typical order from below and give no
law for the order, so under the Formulation they leave the second question open.

Two claims are recorded, one pending and one accepted. The first,
[[problems/group_theory/E1162/claims/2026_10_01_sarid|Sarid 2026]], asserts
$f(n)=L_n(1+O(2^{-cn}))$ for an explicit $L_n$, the product of $n!$, the
number of subspaces of $\mathbb{F}_2^{\lfloor n/2\rfloor}$ and a coefficient
of an explicit generating function, by showing that all but an exponentially
small share of the subgroups are built from four small permutation groups.
It is unreviewed and unpublished, and its Lean development takes outside
results as hypotheses, so it stays claimed. The claimant files it as a full
proof, but it answers only the first question, so its page settles the
formula question alone.

The second,
[[problems/group_theory/E1162/claims/2026_12_05_plasma_ai|Plasma AI 2026]], is
a separate Lean formalization whose compared theorems state $f(n)/L_n\to1$,
with no rate, and, for a uniformly random subgroup $H$ of $S_n$, that
$(\log_2|H|-\mu_n)/\sigma_n$ converges in distribution to the standard normal
law, with an explicit centering $\mu_n\sim3n/8$ and a scale $\sigma_n$ of
order $n^{1/4}$; under the Formulation that is a limit law of the kind the
second question asks for. The count is Sarid's theorem; the order law is
credited to Plasma AI by the formalization. This corpus built the
formalization on its pinned toolchain and replayed the seven theorems from an
empty kernel environment on 2026-12-05
([[../library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/replay_receipt|receipt]]).
A graded statement review of the same day
([[../library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/_index|its record]])
finds both questions stated, the first by the count limit, read as a relative
limit against an explicit leading term with no rate, and the second by the
Gaussian law. The claim is accepted on that basis and is full, so the problem
is solved.

Search scope: the erdosproblems.com problem page, its proof-claims tab and the
claimant's repository, and the preprint of Roney-Dougal and Tracey.

## Scoped deduction

The [[research/methods/subgroup_counting_interfaces|counting and conditioning analysis]]
checks why the logarithmic estimate supplies no relative asymptotic, why
Theorem 5's nilpotence conditioning cannot be dropped, and what Theorem 6
says about the order. It preserves the distinction between any statistical
theorem and the limit law chosen in the Formulation. Its source statements
are inspected, without an independent proof audit.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/_index|plasma_ai_2026_counts_orders_subgroups_symmetric_group]]
- [[../library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/count_asymptotic|plasma_ai_2026_counts_orders_subgroups_symmetric_group / count_asymptotic]]
- [[../library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/order_concentration|plasma_ai_2026_counts_orders_subgroups_symmetric_group / order_concentration]]
- [[../library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/order_gaussian_law|plasma_ai_2026_counts_orders_subgroups_symmetric_group / order_gaussian_law]]
- [[../library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/_index|plasma_ai_2026_law_uniform_subgroup_orders]]
- [[../library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/uniform_subgroup_order_laws|plasma_ai_2026_law_uniform_subgroup_orders / uniform_subgroup_order_laws]]
- [[../library/group_theory/roneydougal_2025_subgroups_symmetric_groups_enumeration_asymptotic_properties/_index|roneydougal_2025_subgroups_symmetric_groups_enumeration_asymptotic_properties]]
- [[../library/number_theory/various_1999_some_pauls_favorite_problems/_index|various_1999_some_pauls_favorite_problems]]

<!-- END problem library links -->
