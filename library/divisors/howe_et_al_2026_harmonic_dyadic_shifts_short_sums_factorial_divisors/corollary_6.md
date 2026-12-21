---
name: divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors/corollary_6
title: Corollary 6
desc: |
  The authors claim all three bounds of Problem 18, using exponent ten
  for each strict polylogarithmic inequality.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors/_index|Howe, Huffman, Kohlmeyer and Kruer]],
`paper/manuscript.md`, Section 7, Corollary 6. See also the declarations
`Erdos18.erdos_18a`, `erdos_18b` and `erdos_18c` in
`lean/Erdos18c/OriginalStatement.lean`.

**Statement.** For practical $m$, let $h(m)$ be the maximum over
$1\le R\le m$ of the minimum number of distinct divisors summing to $R$.
The corollary claims that infinitely many factorials $m$ satisfy
$h(m)<(\log\log m)^{10}$, that for every real $\varepsilon>0$ eventually
$h(n!)<n^\varepsilon$, and that eventually $h(n!)<(\log n)^{10}$.
The Lean targets ask for some positive exponent in the first and third
inequalities. Including the endpoint $m$ has no effect for $m\ge2$.

**Proof pointer.** By the claimed
[[divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors/theorem_1|ninth-power estimate]],
the constant is absorbed in one extra logarithm. Powers of $\log n$
grow more slowly than $n^\varepsilon$, and $(n+1)!\ge2^n$ gives
$\log(n+1)\le4\log\log((n+1)!)$ for large $n$. Factorials are practical.

**Read status.** Claims checked on 2026-12-20. The deduction in Section 7
and the copied Lean definitions and targets were read. The Lean proof was
not built or replayed here.
