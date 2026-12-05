---
name: group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/order_concentration
title: The log order of a random subgroup of S_n concentrates at 3/8
desc: |
  For a uniformly random subgroup H of S_n, log_2 |H| / n tends to 3/8 in
  probability; stated and proved in the separate Lean formalization as a lower
  count and as a consequence of the count asymptotic.
created: 2026-12-05T05:46:45Z
updated: 2026-12-05T07:53:40Z
---

***

## Statement

Let $s_n$ and $M_n$ be as on the
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/count_asymptotic|count asymptotic]]'s
page, and choose $H$ uniformly from the $s_n$ subgroups of $S_n$. Then:

1. for every $\varepsilon>0$ and every $\delta>0$ there is $N$ such that, for
   every $n\ge N$, at least $(1-\delta)M_n$ subgroups $H$ of $S_n$ satisfy
   $|\log_2|H|/n-3/8|<\varepsilon$;
2. if $s_n/M_n\to1$, then for every $\varepsilon>0$,
   $\Pr\big(|\log_2|H|/n-3/8|<\varepsilon\big)\to1$ as $n\to\infty$.

Item 1 uses no upper bound on $s_n$. Item 2 says that, given the count
asymptotic, $\log_2|H|/n$ tends to $3/8$ in probability.

The unconditional statement, that $\log_2|H|/n\to3/8$ in probability, is not
one of the compared statements. It follows by applying item 2 to item 1 of the
count asymptotic's page, two compared statements, and it also follows from the
Gaussian order law, since $\mu_n/n\to3/8$ and $\sigma_n/n\to0$.

**Source.** The separate formalization identified on the
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/_index|source card]]:
`Solution.lean` exports `Erdos1162.subgroup_order_concentration_count_lower`
(item 1) and `Erdos1162.subgroup_order_concentration_of_counting_asymptotic`
(item 2), stated at lines 151-155 and 159-162 of `Challenge.lean`. The event is
`|Real.logb 2 (Nat.card H) / n - 3 / 8| < ε`, with `n` cast to a real number
and a strict inequality; at $n=0$ Lean's division by zero gives $0$, which does
not affect either statement. Item 1 bounds the cardinality of the subtype of
subgroups in the event below by `(1 - δ) * subgroupCountBenchmark n`
eventually along `atTop`, for real `ε > 0` and `δ > 0`. Item 2 takes
`hcount : SubgroupCountingAsymptotic` and asks that `fraction n` of the event
tend to `1`. `fraction` is described on the Gaussian order law's page and
`subgroupCountBenchmark` and `SubgroupCountingAsymptotic` on the count
asymptotic's page; `Erdos1162/Statement.lean` (lines 26-53) repeats them for
`Solution.lean`, word for word.

**Proof pointer.** The source's README says that
`Erdos1162/OrderConcentration.lean` proves the concentration at $3/8$, that
`Erdos1162/CountTransfer.lean` transfers order events from the configurations
to all subgroups, and that `blueprint/order_law.md` explains the limit on
paper. `Erdos1162/FinalAssembly.lean` imports the concentration results.

**Read status.** Claims checked: the two target statements and the definitions
they reach were read clause by clause in `Challenge.lean` on 2026-12-05 against
the Statement above, and the definitions of `Erdos1162/Statement.lean` were
compared with them. The proofs were not read line by line. The
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/replay_receipt|mechanical receipt]]
records the build, Comparator, the empty-environment kernel replay and the
standard-axiom closure of both targets. The graded
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/_index|statement review]]
of 2026-12-05 finds both targets faithful to the Statement above. Together they
support acceptance of this external result, with no numerical tier. The paper
proofs in the project's `blueprint/` are accepted by no check here.

**Bears on.**

- [[../wiki/problems/group_theory/E1162/_index|Problem 1162]]: the second
  question, read by the page's Formulation as asking for a limit law for the
  order of a uniformly random subgroup. The concentration is a weaker law than
  the Gaussian one. The source's README says that Max Marquardt's Conjecture
  9.3(ii) predicted it.
