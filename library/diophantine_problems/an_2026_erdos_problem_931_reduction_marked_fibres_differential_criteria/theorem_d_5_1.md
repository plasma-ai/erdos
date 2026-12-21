---
name: diophantine_problems/an_2026_erdos_problem_931_reduction_marked_fibres_differential_criteria/theorem_d_5_1
title: Theorem D.5.1 on finiteness for ordered blocks
desc: |
  An claims that equality of prime factors for disjoint blocks of prescribed
  lengths $k\ge\ell\ge3$ can occur only finitely often.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Theorem D.5.1.** In
[[diophantine_problems/an_2026_erdos_problem_931_reduction_marked_fibres_differential_criteria/_index|An's manuscript]],
write $F_s(z)=\prod_{i=1}^s(z+i)$ and $\operatorname{rad}N=\prod_{p\mid N}p$
over primes. For every fixed pair of integers $k\ge\ell\ge3$, An claims
finiteness of the set defined in Section 1,

$$
\{(u,v)\in\mathbb Z_{\ge0}^2:u+k\le v,\quad
  \operatorname{rad}F_k(u)=\operatorname{rad}F_\ell(v)\}.
$$

**Proof pointer.** Theorem 1.3 and Section 2 reduce an infinite family to
rational functions with one or two poles, using a Belyi polynomial and
radical inequalities on a surface and on curves. For equal polynomial
degrees the paper uses
[[number_theory/liu_2026_number_theory_notes/erdos_931_proposition|Liu's local proposition]].
Section 3 treats equal lengths. Appendix D treats unequal lengths by
differential identities and finite rank calculations.

**Read status.** Claims checked. Section 1 and the final theorem in
Appendix D were read in the manuscript's TeX source on 2026-12-20, with
the outline and parts of the reduction. The proof was not verified.
