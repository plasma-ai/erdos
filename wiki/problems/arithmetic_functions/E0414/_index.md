---
name: problems/arithmetic_functions/E0414
title: Problem 414
desc: |
  Asks whether, under the map $n\mapsto n+\tau(n)$ with $\tau(n)$ the number of
  divisors, the iterates of any two starting integers eventually reach a common
  value.
tags:
- Number theory
- Iterated functions
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-05T22:12:16Z
---

# Problem 414

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E0414/claims/_index|claims/]]: The 1 claim page of Problem 414, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $h_1(n)=h(n)=n+\tau(n)$ (where $\tau(n)$ counts the number of
divisors of $n$) and $h_k(n)=h(h_{k-1}(n))$. Is it true, for any $m,n$, there
exist $i$ and $j$ such that $h_i(m)=h_j(n)$?

**Status.** Open. Mian and Siddique claim that any two positive integers
below $10^8$ have a common iterate, by a certificate that they say their Lean
development checks in the kernel
([[problems/arithmetic_functions/E0414/claims/2026_09_14_mian_siddique|their claim page]]);
no finite range answers the question.

**Source.** [erdosproblems.com/414](https://www.erdosproblems.com/414), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #414,
https://www.erdosproblems.com/414.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/414.lean).
Two Lean developments of the claimed range below $10^8$, the authors' own
and one in Google DeepMind's formal-papers collection, are recorded on
[[problems/arithmetic_functions/E0414/claims/2026_09_14_mian_siddique|Mian and Siddique's claim page]];
neither has been built here.

## Current assessment

The annular transfer construction in
[[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/_index|Li's
Theorem 4.4]] converts coalescence into a precise condition: for every starting
square annulus, some later first-hit transfer image is a singleton. The
construction and this proof were inspected. A bound on static annular width
does not by itself give the dynamic width required by Corollary 5.10.

Theorem 12.2 assumes an eventual two-point frontier, opposite parities when two
points remain, and infinitely many frontiers containing zero. Those hypotheses
remain unproved. The necessary gate equation in Proposition 12.3 is
$\tau((k+1)^2-j)=j$; fixing $j=2$ demands primes $(k+1)^2-2$, and even their
infinitude would not prove reachability of the gates. Variable offsets may
follow another mechanism. Thus the source supplies a representation and
conditional criteria, not a coalescence proof. A finite singleton computation
settles only its specified starts. Mian and Siddique claim one for every
pair of starts below $10^8$: a certificate that the orbits of the $20000$
integers just below $10^8$ all meet
([[problems/arithmetic_functions/E0414/claims/2026_09_14_mian_siddique|their claim page]]).
OEIS A096335 earlier recorded every start up to $50000$ as joining the orbit
of $1$. The universal frontier mechanism is still missing.

## Known Results

- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/_index|Li's preprint]]
  restates the problem as connectedness of the graph joining $n$ to
  $n+\tau(n)$ and as synchronization of finite annular transfer maps, and
  states a bound on the number of components that meet $[1,X]$ and
  sufficient conditions for a positive answer whose hypotheses it does not
  prove; the assessment above discusses it.
- An unsigned comment of [OEIS A096335](https://oeis.org/A096335), an entry
  credited to Jason Earls (28 June 2004) and read on 2026-12-05, records as
  verified that every start up to $50000$ joins the orbit of $1$, so that
  every two starts up to $50000$ have a common iterate.
- Mian and Siddique claim that any two positive integers below $10^8$ have a
  common iterate, by a certificate that they say their Lean development
  checks in the kernel (arXiv:2609.22298, Theorem 4.1, on
  [[../library/arithmetic_functions/mian_2026_kernel_checked_frontier_certificates_erdos_problem_414/theorem_4_1|its result page]]).
  It is a pending partial claim on
  [[problems/arithmetic_functions/E0414/claims/2026_09_14_mian_siddique|its claim page]];
  neither their Lean nor the formalization of the paper in Google DeepMind's
  formal-papers collection has been built here.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/_index|li_2026_square_annular_dynamics_coalescence_frontiers_n]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/corollary_5_10|li_2026_square_annular_dynamics_coalescence_frontiers_n / corollary_5_10]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/proposition_5_1|li_2026_square_annular_dynamics_coalescence_frontiers_n / proposition_5_1]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/proposition_5_4|li_2026_square_annular_dynamics_coalescence_frontiers_n / proposition_5_4]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/proposition_5_8|li_2026_square_annular_dynamics_coalescence_frontiers_n / proposition_5_8]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/proposition_6_1|li_2026_square_annular_dynamics_coalescence_frontiers_n / proposition_6_1]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/proposition_7_1|li_2026_square_annular_dynamics_coalescence_frontiers_n / proposition_7_1]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/proposition_7_5|li_2026_square_annular_dynamics_coalescence_frontiers_n / proposition_7_5]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/theorem_10_3|li_2026_square_annular_dynamics_coalescence_frontiers_n / theorem_10_3]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/theorem_10_6|li_2026_square_annular_dynamics_coalescence_frontiers_n / theorem_10_6]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/theorem_12_2|li_2026_square_annular_dynamics_coalescence_frontiers_n / theorem_12_2]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/theorem_3_4|li_2026_square_annular_dynamics_coalescence_frontiers_n / theorem_3_4]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/theorem_4_4|li_2026_square_annular_dynamics_coalescence_frontiers_n / theorem_4_4]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/theorem_7_2|li_2026_square_annular_dynamics_coalescence_frontiers_n / theorem_7_2]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/theorem_8_14|li_2026_square_annular_dynamics_coalescence_frontiers_n / theorem_8_14]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/theorem_8_23|li_2026_square_annular_dynamics_coalescence_frontiers_n / theorem_8_23]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/theorem_8_3|li_2026_square_annular_dynamics_coalescence_frontiers_n / theorem_8_3]]
- [[../library/arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/theorem_8_7|li_2026_square_annular_dynamics_coalescence_frontiers_n / theorem_8_7]]
- [[../library/arithmetic_functions/mian_2026_kernel_checked_frontier_certificates_erdos_problem_414/_index|mian_2026_kernel_checked_frontier_certificates_erdos_problem_414]]
- [[../library/arithmetic_functions/mian_2026_kernel_checked_frontier_certificates_erdos_problem_414/theorem_4_1|mian_2026_kernel_checked_frontier_certificates_erdos_problem_414 / theorem_4_1]]

<!-- END problem library links -->
