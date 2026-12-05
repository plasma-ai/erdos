---
name: problems/group_theory/E1163
title: Problem 1163
desc: |
  Asks for a statistical description of the arithmetic structure of the orders
  of subgroups of the symmetric group $S_n$.
tags:
- Group theory
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-05T10:40:07Z
---

# Problem 1163

[[problems/group_theory/_index|..]]

[[problems/group_theory/E1163/claims/_index|claims/]]: The 2 claim pages of Problem 1163, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Describe (by statistical means) the arithmetic structure of the
orders of subgroups of $S_n$.

**Status.** Open. The erdosproblems.com proof-claims tab carries one partial
proof claim: a count of the subgroups of the symmetric group of a prescribed
power-of-two order. erdosproblems.com shows no verdict, and its label was
unchanged (proof-claims thread accessed 2026-10-06). The claim is recorded on
its claim page. A second claim, Plasma AI's separate Lean formalization made
public on 5 December 2026, proves limit laws for the order of a uniformly
random subgroup and bounds on the number of distinct subgroup orders; it is
accepted and partial, and is recorded on its claim page. It is accepted on this
corpus's rebuild, Comparator check and kernel replay of the formalization and a
graded fresh-context statement review, as the claim page states.

**Source.** [erdosproblems.com/1163](https://www.erdosproblems.com/1163),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1163,
https://www.erdosproblems.com/1163.

**References.**

- [Va99] Various, Some of Paul's favorite problems. Booklet produced for the
  conference "Paul Erdős and his mathematics", Budapest, July 1999 (1999).

**Formalization.** Plasma AI's separate Lean development
[plasma-ai/erdos-1163](https://github.com/plasma-ai/erdos-1163) states and
proves seven theorems on the order of a uniformly random subgroup of $S_n$ and
on the number of distinct subgroup orders, recorded on
[[problems/group_theory/E1163/claims/2026_12_05_plasma_ai|its claim page]] and
its
[[../library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/_index|source card]].
The card holds this corpus's replay receipt for the seven theorems and a graded
statement review of their statements, which finds the claim partial.

## Current assessment

**The question (erdosproblems.com formulation of 2026-09-04).** The statement
above; OPEN. The erdosproblems.com commentary says that the problem is
reproduced word for word from [Va99], where it is attributed to Erdős and Turán,
and that the curator is not certain what it asks for. The question is a request
for a description, so what would count as a complete answer is not fixed by the
statement; this page records no interpretation of its own and no assessment
of the mathematics, and no literature search beyond erdosproblems.com and this
corpus's library was made.

**Claims.** Two partial claims, one pending and one accepted. The first,
[[problems/group_theory/E1163/claims/2026_09_04_tienxion|a count of the subgroups of prescribed power-of-two order]]
(2026-09-04, developed with OpenAI GPT-6, as the erdosproblems.com entry names
the system), asserts that for $\lfloor n/4\rfloor\le j\le\lfloor n/2\rfloor$ the
number of subgroups of $S_n$ of order $2^j$ has base-two logarithm
$n^2/16+O(n\log n)$, uniformly in $j$. It counts subgroups of one range of
orders and, as its author states, does not describe the distribution of the
orders of a random subgroup; it is unreviewed and stays `claimed`. The second,
[[problems/group_theory/E1163/claims/2026_12_05_plasma_ai|Plasma AI's Lean theorems on the order of a uniformly random subgroup]]
(2026-12-05), states that for a subgroup drawn uniformly from all subgroups of
$S_n$ the order is, with probability tending to one, a power of $2$ for even
$n$ and $3$ times a power of $2$ for odd $n$, with prime factors $\{2\}$ and
$\{2,3\}$ respectively; that its exponent of $2$ has a Gaussian limit after
explicit centering and scaling; and that its law approaches an explicit finite
law in total variation. It also bounds the logarithm of the number of distinct
subgroup orders between $\tfrac{(\log2)^2}{4}\sqrt{n/\log n}$ and
$125\sqrt{n/\log n}$ for large $n$. These bear on the first two readings listed
below, the second only by bounds, and on neither as this page's own reading.
This corpus built the formalization on its pinned toolchain and replayed the
seven theorems from an empty kernel environment on 2026-12-05
([[../library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/replay_receipt|receipt]]).
A graded statement review of the same day
([[../library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/_index|its record]])
finds the seven statements faithful, with the verdict refutation-failed, and
the review and both its grades find the claim partial, since the first reading
is answered by limit laws, the second only bounded and the third not
addressed. The claim is accepted on that basis and is partial, so the
frontmatter standing stays open. This page records nothing about the standing
of
[[problems/group_theory/E1162/_index|Problem 1162]], whose second question the
same order laws concern.

**Related results.** Roney-Dougal and Tracey's preprint (arXiv:2503.05416,
unrefereed), carded as
[[../library/group_theory/roneydougal_2025_subgroups_symmetric_groups_enumeration_asymptotic_properties/_index|Roney-Dougal and Tracey 2025]],
proves statistical theorems about a uniformly random subgroup of $S_n$, the
first of the readings listed below. For every $\nu<\tfrac12-\tfrac{\sqrt3}{4}$,
almost every subgroup has a Sylow $2$-subgroup of order at least $2^{\nu n}$,
so the $2$-adic valuation of its order is at least $\nu n$ with probability
tending to one (Theorem 6), and almost every nilpotent subgroup is a $2$-group
(Theorem 5). Its count of $p$-subgroups, $p^{n^2/(4p^2)}2^{O(n\log n)}$
(Theorem 2), gives for $p=2$ the upper half of the first pending claim's
estimate.
The paper is not a claim on this problem: erdosproblems.com does not credit it
here, and this page adopts no reading under which these theorems would settle
anything.

**Search scope.** The erdosproblems.com problem page, commentary, discussion
thread and proof-claims page, and the claimant's web page. On 2026-10-07 the
discussion thread held two posts (1 March and 29 April 2026) proposing readings
of the question, which this page lists as candidates and not as its own
interpretation: the order of a subgroup chosen uniformly at random from all
subgroups of $S_n$, with its logarithm, its $p$-adic valuations and its number
of prime factors as the statistics; the set of orders of subgroups as a subset
of the divisors of $n!$; and the order of the subgroup generated by a few random
permutations. arXiv, Crossref, MathSciNet, zbMATH, Google Scholar and X were not
searched.

**Remaining gaps.** (1) The intended question has not been pinned down, and
beyond Roney-Dougal and Tracey's paper the literature on the orders of
subgroups of $S_n$, including the work of Kovács and Praeger that the claim
cites, was not searched. (2) The first pending claim has no referee or
reviewer and no manuscript record, and no check of its argument is recorded.
(3) The accepted claim is partial: it gives limit laws without rates for the
first reading, only bounds the size of the set of orders for the second, with
the sharp constant open, and does not address the third.

## Scoped deduction

The [[research/methods/subgroup_counting_interfaces|counting and conditioning analysis]]
uses uniform sampling from concrete subgroups. For every fixed odd prime
$p$ it derives an exponentially small probability of being a $p$-group
from the held statements, which says nothing by itself about $p$ dividing
the order. It also preserves the source's nilpotence condition and gives
no complete arithmetic distribution.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/_index|plasma_ai_2026_law_uniform_subgroup_orders]]
- [[../library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/distinct_order_count|plasma_ai_2026_law_uniform_subgroup_orders / distinct_order_count]]
- [[../library/group_theory/plasma_ai_2026_law_uniform_subgroup_orders/uniform_subgroup_order_laws|plasma_ai_2026_law_uniform_subgroup_orders / uniform_subgroup_order_laws]]

<!-- END problem library links -->
