---
name: problems/integer_sequences/E0820/claims/2025_10_15_fan_pollack
title: Fan and Pollack's golden-ratio lower bound for the coprimality threshold
desc: |
  Fan and Pollack's refereed lower bound for the shifted-prime divisor
  function, proved under GRH for Dirichlet $L$-functions, a theorem, gives
  $H(n)>\exp(n^{(\log((1+\sqrt5)/2)-\epsilon)/\log\log n})$ for infinitely
  many $n$ by Erdős's Fermat argument. A partial claim on the lower growth
  constant.
authors:
- Kai (Steve) Fan
- Paul Pollack
status: claimed
claim: proved
scope: partial
published: 2025-10-15
submitted: null
links:
- url: https://arxiv.org/abs/2510.14167v1
  kind: preprint
  date: 2025-10-15
- url: https://doi.org/10.5281/zenodo.23017984
  kind: paper
  date: 2026-09-28
created: 2026-11-25T05:48:22Z
updated: 2026-11-26T00:27:26Z
---

***

**Claim.** With $H(n)$ as in the modified Statement of
[[problems/integer_sequences/E0820/_index|Problem 820]] and
$\varphi=(1+\sqrt5)/2$, there is an infinite set of integers $n$ such that,
for every $\epsilon>0$, all sufficiently large $n$ in the set satisfy

$$
H(n)>\exp\!\left(n^{(\log\varphi-\epsilon)/\log\log n}\right).
$$

So the limit superior $c_H$ of $\log\log H(n)\,\log\log n/\log n$ satisfies
$c_H\ge\log\varphi=0.4812\ldots$.

**Argument.** Theorem 1.1 of K. Fan and P. Pollack, *The maximal order of
the shifted-prime divisor function*, arXiv:2510.14167v1 (Theorem 1 of the
*Integers* version), proves under the generalized Riemann hypothesis for
Dirichlet $L$-functions that
$\omega^*(n)>\exp((\log\varphi+o(1))\log n/\log\log n)$ for infinitely many
$n$
([[../library/integer_sequences/fan_2025_maximal_order_shifted_prime_divisor_function/theorem_1_1|its
result page]]); the hypothesis enters only through primes in progressions
modulo $d\le x^{1/2}/(\log x)^3$, the Dirichlet $L$-functions modulo $d$
([[../library/integer_sequences/fan_2025_maximal_order_shifted_prime_divisor_function/grh_divisor_family|the
GRH divisor family]]). That hypothesis is a theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]]),
imprimitive characters included. The transfer to $H(n)$ is the
Fermat/product argument of
[[../library/integer_sequences/fan_2025_maximal_order_shifted_prime_divisor_function/h_n_corollary|the
derived $H(n)$ corollary]], which gives $\log H(n)>\omega^*(n)$ once
$\omega^*(n)$ exceeds an absolute constant; along Fan and Pollack's sequence,
for each $\epsilon>0$, $\omega^*(n)>n^{(\log\varphi-\epsilon)/\log\log n}$
for all large members, hence the claim. Van Doorn's erdosproblems.com comment
of 17 July 2026 applies this argument only to Fan and Pollack's unconditional
constant, which he gives as $c=0.67\cdot\log2$; it does not mention their
bound under the generalized Riemann hypothesis. The step from that bound to
$H(n)$ was first stated, as far as found, in the note results/0820 of Manan
Gupta's
[[../library/number_theory/gupta_2026_erdos_problem_notes/_index|erdos-notes collection]],
first public on 23 November 2026, an AI-assisted, unrefereed note; the
completion this page records is that step, and its warrant here is the
inequality $\log H(n)>\omega^*(n)$ of the derived corollary linked above,
applied to Fan and Pollack's bound under the generalized Riemann hypothesis.
A search of 2026-11-25 for earlier statements of the step covered the
corpus's own library and the problem's sources, the cached erdosproblems.com
pages, thread and proof claims, arXiv, the formal-conjectures files, the
community database and public repositories of AI-assisted work; it did not
cover MathSciNet, zbMATH, books or the survey literature outside the library.
It found none: Fan and Pollack's paper, in both editions the library holds,
does not mention $H(n)$ or Erdős's problem; Erdős's 1974 paper gives the
Fermat argument without any such constant; and the erdosproblems.com thread
names Fan and Pollack only in van Doorn's comment, while neither it nor the
proof claims mention the generalized Riemann hypothesis.

**Covers.** The infinitely-often lower inequality of the second question
with $c=\log\varphi$. With the pending upper bound of
[[problems/integer_sequences/E0820/claims/2026_07_16_price|Price's claim]],
the problem page's limit-superior argument would give
$\log\varphi\le c_H\le\log2$. Not covered: whether $H(n)=3$ infinitely
often, the existence of a constant $c$ with the matching eventual upper
bound, and the question on $K(n)$.

**Depends on.**
[[../library/integer_sequences/fan_2025_maximal_order_shifted_prime_divisor_function/theorem_1_1|Fan
and Pollack's Theorem 1.1]],
[[../library/integer_sequences/fan_2025_maximal_order_shifted_prime_divisor_function/h_n_corollary|the
Fermat/product transfer to $H(n)$]] and
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]].

**Standing.** The paper is refereed: *Integers* 26A (2026), #A9. The claim
adds the discharge of its hypothesis and the transfer to $H(n)$, and is
claimed until this project's reviewer signs off on both.
