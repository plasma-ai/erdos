---
name: problems/integer_sequences/E0695
title: Problem 695
desc: |
  Asks whether primes $p_1<p_2<\cdots$ with $p_{i+1}\equiv1\pmod{p_i}$ must have
  $p_k^{1/k}\to\infty$, and whether such a sequence exists with
  $p_k\le\exp(k(\log k)^{1+o(1)})$.
tags:
- Number theory
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-11-26T20:50:55Z
---

# Problem 695

[[problems/integer_sequences/_index|..]]

***

**Statement.** Let $p_1<p_2<\cdots$ be a sequence of primes such that
$p_{i+1}\equiv 1\pmod{p_i}$. Is it true that

$$
\lim_k p_k^{1/k}=\infty?
$$

Does there exist such a sequence with

$$
p_k \leq \exp(k(\log k)^{1+o(1)})?
$$

**Status.** Open.

**Source.** [erdosproblems.com/695](https://www.erdosproblems.com/695), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #695,
https://www.erdosproblems.com/695.

**References.**

- [Er79e] [[../library/divisors/erdos_1979_unconventional_problems_number_theory_asterisque/_index|Erdős, Paul, Some unconventional problems in number theory]]. Astérisque
  (1979), 73-82.
- [FKL10] Ford, Kevin and Konyagin, Sergei V. and Luca, Florian, Prime chains
  and Pratt trees. Geom. Funct. Anal. (2010), 1231-1258.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/695.lean).

## Current assessment

These deductions leave the full question unresolved. They have author-recorded
standing; this assessment is limited to the arguments and source interfaces
stated below. No comprehensive search for recent proof claims is recorded here.

Write
$p_{i+1}=m_i p_i+1$. Except possibly at the first prime 2,
$m_i$ is even and at least 2, so $p_i$ grows geometrically and
$$
 \log p_k=\sum_{i<k}\log m_i+O(1).
$$
The correction is bounded because
$\sum_i\log(1+1/(m_i p_i))<\infty$.
Thus the first question is exactly whether the averages of
$\log m_i$ tend to infinity, not just whether the multipliers
are unbounded.

An eventually periodic multiplier word is impossible. If $M$ is its period
product, sampling a fixed phase gives $Q_{t+1}=M Q_t+B$ with fixed positive
integer $B$. Start at a sufficiently late prime $q$ so $q\nmid M$. Modulo $q$,
this affine map is a permutation. The orbit from $Q_0\equiv0$ returns to 0
within at most $q$ steps. The corresponding integer term is larger than $q$ and
divisible by $q$, a contradiction. Aperiodic bounded-alphabet words remain
outside the argument.

Ford–Konyagin–Luca's §1.3 remark and Theorem 4 held account were read. A
hypothetical least-prime bound $p_{i+1}\le p_i(\log p_i)^C$ would give $\log
p_k=O(k\log k)$, sufficient for the existence question. Indeed $x_i=\log p_i$
satisfies $x_{i+1}\le x_i+C\log x_i+O(1)$; induction gives $x_i\le D i\log(i+2)$
for sufficiently large $D$. A fixed-power least-prime estimate gives only $\log
p_k=O(C_1^k)$, much weaker. Theorem 4's almost-all-prime height bound cannot be
imposed on a particular chain, which may lie in the exceptional set.

For the chain of least primes ($p_1=2$, $p_{i+1}$ the least prime
$\equiv1\pmod{p_i}$) that deduction is Erdős's [Er79e, p. 81], who notes that
it easily follows from Linnik's theorem that some sequence of such primes has
$p_i<\exp\exp(Ci)$ for every $i$, and Ford, Konyagin and Luca's: their §1.3
remark takes $p_{i+1}\le p_i^L$ from Linnik's theorem, which gives
$\log p_k\le L^{k-1}\log2$, and concludes $H(p_k)\ge\log\log p_k/\log L$,
where $H(p)$ is the length of the longest prime chain ending at $p$. With the
generalized Riemann hypothesis for Dirichlet $L$-functions a theorem, the
same deduction runs with the exponent $2$ in place of $L$, up to a logarithm:
$\log p_k=O(2^k)$, the bound above with $C_1=2$. The input is
[[../library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/corollary_1_2|Lamzouri,
Li and Soundararajan's Corollary 1.2]] (§1.2 of arXiv:1309.3595v1 and v3;
published in Math. Comp. 84 (2015), whose text was not compared), proved by
its authors and recorded on its result page as claims checked, its proof and
the authors' computation for $q\le20000$ not checked here: "Assume GRH. Let
$q>3$, and let $a\pmod q$ be a reduced residue class." Then the least prime
$P(a,q)$ in the progression $a\pmod q$ satisfies
$P(a,q)\le(\phi(q)\log q)^2$. Its GRH, that every zero of the
completed $L$-function of a primitive character has real part $1/2$, is
`LFunction_eq_zero_re`
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]])
together with the classical fact that every such zero is a zero of
$L(s,\chi)$ with $0<\operatorname{Re}s<1$; the Riemann hypothesis for
$\zeta$, which the proof also uses ("Assume RH", Lemmas 2.1 and 2.4), is
`riemannHypothesis`
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]). Proof: the chain begins $2,3,7$, so
for $i\ge3$ the prime $p_i$ exceeds $3$, and the corollary with $q=p_i$ and
$a=1$ gives $p_{i+1}\le((p_i-1)\log p_i)^2$, hence $x_{i+1}<2x_i+2\log x_i$
for $x_i=\log p_i$. As $\log x\le x/2$ for $x>0$, $x_{i+1}<3x_i$, so
$\log x_i\le(i-3)\log3+\log\log7\le2i$ for $i\ge3$. Then $z_i=x_i/2^i$
satisfies $z_{i+1}<z_i+\log(x_i)/2^i\le z_i+2i/2^i$, and
$\sum_{i\ge3}2i/2^i=2$, so $z_k<z_3+2<3$ for $k\ge3$; with $k\le2$ checked
directly, $\log p_k<3\cdot2^k$ for every $k$. The deduction is Erdős's and
Ford, Konyagin and Luca's with the exponent changed; the arithmetic for the
exponent $2$ is author-recorded by Plasma AI, without independent review.
This page makes no claim of priority, and the bound answers neither question.

The missing step is uniform control of every prime chain for part
one, or a sufficiently short least-prime-in-progression bound for part two. A
proposed finite-alphabet obstruction must rule out all
aperiodic paths, not just cycles; a proposed upper construction must supply the
least-prime bound it consumes. Stop at almost-all prime statements, periodic
multiplier exclusions, or Linnik's double-exponential-scale iteration.

Source interfaces:
[[../library/integer_sequences/ford_2010_prime_chains_pratt_trees/remark_p4|Section
1.3 least-prime chain and its conditional growth consequence]];
[[../library/integer_sequences/ford_2010_prime_chains_pratt_trees/theorem_4|Theorem
4 and exceptional-set limitation]].

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/ford_2010_prime_chains_pratt_trees/_index|ford_2010_prime_chains_pratt_trees]]
- [[../library/integer_sequences/ford_2010_prime_chains_pratt_trees/remark_p4|ford_2010_prime_chains_pratt_trees / remark_p4]]
- [[../library/integer_sequences/ford_2010_prime_chains_pratt_trees/theorem_1|ford_2010_prime_chains_pratt_trees / theorem_1]]
- [[../library/integer_sequences/ford_2010_prime_chains_pratt_trees/theorem_3|ford_2010_prime_chains_pratt_trees / theorem_3]]
- [[../library/integer_sequences/ford_2010_prime_chains_pratt_trees/theorem_4|ford_2010_prime_chains_pratt_trees / theorem_4]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions / l_function_eq_zero_re]]
- [[../library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/_index|lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue]]
- [[../library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/corollary_1_2|lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue / corollary_1_2]]

<!-- END problem library links -->
