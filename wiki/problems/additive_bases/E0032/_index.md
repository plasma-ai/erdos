---
name: problems/additive_bases/E0032
title: Problem 32
desc: |
  Asks how sparse a set $A$ can be if every large integer is a prime plus an
  element of $A$, measured against $(\log N)^2$.
tags:
- Number theory
- Additive bases
status: open
claim: none
parts: [existence, log, liminf]
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
---

# Problem 32

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0032/claims/_index|claims/]]: The 2 claim pages of Problem 32, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Is there a set $A\subset\mathbb{N}$ such that

$$
\lvert A\cap\{1,\ldots,N\}\rvert = o((\log N)^2)
$$

and such that every large integer can be written as $p+a$ for some prime $p$ and
$a\in A$?

Can the bound $O(\log N)$ be achieved? Must such an $A$ satisfy

$$
\liminf \frac{\lvert A\cap\{1,\ldots,N\}\rvert}{\log N}> 1?
$$

**Status.** It is open whether one can improve Erdős's $O((\log N)^2)$ to
$o((\log N)^2)$. Writing $A(N)=\lvert A\cap[1,N]\rvert$,
[[problems/additive_bases/E0032/claims/2026_10_09_radomskii|Radomskii]]
claims $A(N)\gg\log N\log\log N$ for every additive complement of the primes,
which would rule out $O(\log N)$.
[[problems/additive_bases/E0032/claims/1998_01_01_ruzsa|Ruzsa's Theorem 2]]
answers the third question yes by giving
$\liminf A(N)/\log N\ge e^\gamma\approx1.781$.

**Source.** [erdosproblems.com/32](https://www.erdosproblems.com/32), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #32,
https://www.erdosproblems.com/32.

**References.**

- [Er54] Erdős, Paul, Some results on additive number theory. Proc. Amer. Math.
  Soc. (1954), 847-853.
- [Gu04] Guy, Richard K., Unsolved problems in number theory. Third edition,
  Problem Books in Mathematics, Springer, New York (2004), xviii+437 pp.;
  section E1 "A thin sequence with all numbers equal to a member plus a
  prime", pp. 311--312: the prize question whether a sequence with
  $A(x)<c\ln x$ can have every large integer of the form $p+a_i$.
  Library home:
  [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]].
- [Ko96] Kolountzakis, Mihail N., On the additive complements of the primes and
  sets of similar growth. Acta Arith. (1996), 1-8.
- [Lo54] Lorentz, G. G., On a problem of additive number theory. Proc. Amer.
  Math. Soc. (1954), 838-841.
- [Ru98c] Ruzsa, Imre Z., On the additive completion of primes. Acta Arith.
  (1998), 269-275.
- [Wo96] Wolke, Dieter, On a problem of Erdős in additive number theory. J.
  Number Theory (1996), 209-213.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/32.lean)
cites Mira Leung's Lean disproof of the logarithmic bound. The Lean proofs
by ovolee37 and Leung are described on
[[problems/additive_bases/E0032/claims/2026_10_09_radomskii|Radomskii's claim page]].

## Current assessment

Radomskii's proposed lower bound would still allow, for example,
$A(N)\asymp(\log N)^{3/2}$. The difficulty at that size is to cover every
sufficiently large integer.

In
[[../library/additive_bases/ruzsa_1998_additive_completion_primes/_index|Ruzsa's
Theorem 1(b)]], taking the auxiliary function $\omega(x)=\sqrt{\log x}$ gives a
set $B$ with $B(x)=O((\log x)^{3/2})$ and density-one coverage by primes plus
$B$. This has the requested small size but still allows infinitely many missing
integers. Repairing each missing integer $e$ separately by adding $e-2$ may
cost $o(x)$ new shifts, far more than $o((\log x)^2)$. Theorem 2 is a lower
bound and does not repair these exceptions.

The comparison covers Ruzsa's statements and construction setup, Radomskii's
preprint and the statements and final steps of the two Lean proofs. Neither
Lean proof was built or replayed here.

## Known Results

[[../library/additive_bases/erdos_1954_results_additive_number_theory/theorem_1|Erdős's Theorem 1]]
improved Lorentz's $O((\log N)^3)$ [Lo54] to $O((\log N)^2)$ by choosing
blocks of shifts that cover successive intervals. Guy [Gu04] reports a prize
from Erdős for the question about $O(\log N)$.

For a sumset of density one, Wolke [Wo96] obtained $(\log N)^{1+o(1)}$,
Kolountzakis [Ko96] obtained $O((\log N)\log\log N)$ and Ruzsa [Ru98c]
obtained $O(\omega(N)\log N)$ for any $\omega(N)\to\infty$. Ruzsa's
Theorem 1(a) gives $O(\log N)$ if lower density greater than
$1-\varepsilon$ suffices for a fixed $\varepsilon>0$.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/erdos_1954_results_additive_number_theory/_index|erdos_1954_results_additive_number_theory]]
- [[../library/additive_bases/erdos_1954_results_additive_number_theory/theorem_1|erdos_1954_results_additive_number_theory / theorem_1]]
- [[../library/additive_bases/erdos_1954_results_additive_number_theory/theorem_2|erdos_1954_results_additive_number_theory / theorem_2]]
- [[../library/additive_bases/kolountzakis_1996_additive_complements_primes_sets_similar_growth/_index|kolountzakis_1996_additive_complements_primes_sets_similar_growth]]
- [[../library/additive_bases/kolountzakis_1996_additive_complements_primes_sets_similar_growth/corollary_1|kolountzakis_1996_additive_complements_primes_sets_similar_growth / corollary_1]]
- [[../library/additive_bases/kolountzakis_1996_additive_complements_primes_sets_similar_growth/theorem_1|kolountzakis_1996_additive_complements_primes_sets_similar_growth / theorem_1]]
- [[../library/additive_bases/kolountzakis_1996_additive_complements_primes_sets_similar_growth/theorem_2|kolountzakis_1996_additive_complements_primes_sets_similar_growth / theorem_2]]
- [[../library/additive_bases/lorentz_1954_problem_additive_number_theory/_index|lorentz_1954_problem_additive_number_theory]]
- [[../library/additive_bases/lorentz_1954_problem_additive_number_theory/theorem_1|lorentz_1954_problem_additive_number_theory / theorem_1]]
- [[../library/additive_bases/ovolee37_2026_disproof_log_bound_additive_complements_primes/_index|ovolee37_2026_disproof_log_bound_additive_complements_primes]]
- [[../library/additive_bases/ovolee37_2026_disproof_log_bound_additive_complements_primes/oma_disproof|ovolee37_2026_disproof_log_bound_additive_complements_primes / oma_disproof]]
- [[../library/additive_bases/ruzsa_1998_additive_completion_primes/_index|ruzsa_1998_additive_completion_primes]]
- [[../library/additive_combinatorics/erdos_1956_problems_results_additive_number_theory/_index|erdos_1956_problems_results_additive_number_theory]]
- [[../library/additive_combinatorics/erdos_1956_problems_results_additive_number_theory/problem_p133|erdos_1956_problems_results_additive_number_theory / problem_p133]]
- [[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|leung_2026_formal_conjectures_proofs]]
- [[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_32_log_bound|leung_2026_formal_conjectures_proofs / erdos_32_log_bound]]
- [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]]

<!-- END problem library links -->
