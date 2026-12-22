---
name: problems/covering_systems/E1188
title: Problem 1188
desc: |
  The number $F(x)$ of minimal distinct covering systems with moduli
  at most $x$ satisfies $\log\log F(x)\sim\log x$.
tags:
- Number theory
- Covering systems
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T06:05:09Z
---

# Problem 1188

[[problems/covering_systems/_index|..]]

[[problems/covering_systems/E1188/claims/_index|claims/]]: The 2 claim pages of Problem 1188, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Call a set of distinct integers $1<n_1<\cdots<n_k$ with
associated congruence classes $a_i\pmod{n_i}$ a distinct covering system if
every integer satisfies at least one of these congruences. A minimal distinct
covering system is one such that no proper subset forms a covering system.

Let $F(x)$ count the number of minimal distinct covering systems with all moduli
in $[1,x]$. Estimate $F(x)$.

**Formulation.** The erdosproblems.com question counts systems
separately. Two systems can share moduli. Erdős [Er80, p. 95] asked
for the largest number $j_x$ of covering systems with moduli below
$x$ and distinct across all the systems together. He expected $j_x$
to tend slowly to infinity.
[[../library/covering_systems/hough_2015_solution_minimum_modulus_problem_covering_systems/theorem_1|Hough's Theorem 1]]
[Ho15] bounds the least modulus of each system by $10^{16}$.
Those least moduli must all differ, so $j_x$ is bounded. Van Doorn
pointed out the distinction in the erdosproblems.com discussion on
17 April 2026. The curator agreed and retained the question about
$F(x)$.

**Status.** [[problems/covering_systems/E1188/claims/2026_07_12_snyder|Colin Snyder]]
submitted Star Fleet Math's estimate $F(x)=\exp(x^{1+o(1)})$.
The construction and an elementary upper bound give

$$
\frac{x}{(\log x)^4}\ll\log F(x)\ll x\log x.
$$

Thus $\log\log F(x)\sim\log x$. The bounds leave the order of
$\log F(x)$ undetermined.

**Source.** [erdosproblems.com/1188](https://www.erdosproblems.com/1188)
and its [discussion](https://www.erdosproblems.com/forum/thread/1188)
(accessed 6 October 2026). T. F. Bloom, Erdős Problem #1188.

**References.**

- [BBMST24] Balister, Paul and Bollobás, Béla and Morris, Robert and
  Sahasrabudhe, Julian and Tiba, Marius, The structure and number of Erdős
  covering systems. J. Eur. Math. Soc. (JEMS) 26 (2024), no. 1, 75–109.
- [Er80] Erdős, Paul, A survey of problems in combinatorial number theory. Ann.
  Discrete Math. (1980), 89-115.
- [Ho15] Hough, Bob, Solution of the minimum modulus problem for covering
  systems. Ann. of Math. (2) (2015), 361-382.

**Formalization.** The [formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/1188.lean)
of 18 September 2026 links to a
[copy of the Lean proof](https://github.com/williamjblair/lean-proofs/blob/4f915a323443bfb1709a6805a013812016dca88a/starfleet/erdos-1188/Research/SparseAsymptotic.lean)
in Will Blair's repository. The
[[problems/covering_systems/E1188/claims/2026_07_12_snyder|claim page]]
distinguishes that project from the written proof used here.

## Current assessment

The question asks for an estimate without prescribing a precision.
The [[../library/covering_systems/snyder_2026_erdos_problem_1188/erdos1188_loglog_ratio_tendsto_one|Star Fleet Math construction]]
determines the leading term of $\log\log F(x)$ for the full count.
It uses the first $m$ primes and one closing prime. For each nonzero
residue at a late prime, choose one of two pairs of earlier primes
and require residue zero at both. The first nonzero base residue
ensures coverage. When all base residues vanish, exactly one closing
class applies. For each base prime $p_i$, the closing class for
residue $i$ requires zero modulo $p_i$. Thus a vector whose only
nonzero base residue is $a$ at $p_i$ and whose closing residue is $i$
belongs only to the class for $(i,a)$. The Chinese remainder theorem
realizes each such vector by an integer. Factorization recovers the
choices of pairs from the moduli alone.

The [written proof](claims/evidence/assets/whole_claim/derivation.md)
gives at least $2^{m^2/4}$ different systems, all moduli at most
$30000m^2(\log m)^4$, for every sufficiently large $m$. Put
$b(x)=1+\lfloor\log_2(x+1)\rfloor$ and $D=30000$. Taking
$m=\lfloor\sqrt{x/D}/(\log x)^2\rfloor$ gives the lower bound in

$$
2^{x/(2048D b(x)^4)}\le F(x)\le (x+2)^{x+1}
$$

for every sufficiently large real $x$. Each modulus $d$ offers at
most $d+1$ choices, including omission, which gives the upper bound.
Taking logarithms twice bounds $\log\log F(x)$ between
$\log x-4\log\log x+O(1)$ and $\log x+\log\log x+O(1)$.
These estimates alone cannot distinguish, for example, growth of
$\log F(x)$ proportional to $x$ from growth proportional to $x\log x$.

The erdosproblems.com commentary read on 6 October 2026 gives van
Doorn's elementary $F(x)\gg\log x$ and derives
$F(x)\ge\exp((\log x)^{3-o(1)})$ from
[[problems/covering_systems/E1188/claims/2019_04_09_balister_bollobas_morris_sahasrabudhe_tiba|Balister, Bollobás, Morris, Sahasrabudhe and Tiba]]
[BBMST24]. That deduction requires distinct moduli within each
system, which the paper asserts without detailing how to enforce it.
The construction above enforces distinctness directly.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/covering_systems/klein_2023_jth_smallest_modulus_covering_system/_index|klein_2023_jth_smallest_modulus_covering_system]]
- [[../library/covering_systems/klein_2023_jth_smallest_modulus_covering_system/claim_2_1|klein_2023_jth_smallest_modulus_covering_system / claim_2_1]]
- [[../library/covering_systems/klein_2023_jth_smallest_modulus_covering_system/theorem_1|klein_2023_jth_smallest_modulus_covering_system / theorem_1]]
- [[../library/covering_systems/klein_2023_jth_smallest_modulus_covering_system/theorem_2|klein_2023_jth_smallest_modulus_covering_system / theorem_2]]
- [[../library/covering_systems/snyder_2026_erdos_problem_1188/_index|snyder_2026_erdos_problem_1188]]
- [[../library/covering_systems/snyder_2026_erdos_problem_1188/erdos1188_loglog_ratio_tendsto_one|snyder_2026_erdos_problem_1188 / erdos1188_loglog_ratio_tendsto_one]]

<!-- END problem library links -->
