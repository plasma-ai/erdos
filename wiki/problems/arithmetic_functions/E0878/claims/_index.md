---
name: problems/arithmetic_functions/E0878/claims
desc: The 4 claim pages of Problem 878, one per claimant's result; the problem's standing derives from them.
tags: []
sources: []
created: 2026-10-07T20:32:50Z
updated: 2026-11-25T12:04:16Z
---

# problems/arithmetic_functions/E0878/claims

[[problems/arithmetic_functions/E0878/_index|..]]

[[problems/arithmetic_functions/E0878/claims/2026_09_13_kitamura|2026_09_13_kitamura]]: Kenta Kitamura's AI-assisted Lean 4 development of 13 September 2026 claims
that $f(n)=o(n\log\log n)$ and $F(n)\gg n\log\log n$ on a set of density one.
It also claims that $\max_{n\le x}f(n)\sim x\log x/\log\log x$.

[[problems/arithmetic_functions/E0878/claims/2026_10_16_pauzner|2026_10_16_pauzner]]: Ilia Pauzner's Lean 4 proof, prepared with Gemini 4 Argon and linked from the
formal-conjectures catalog, claims that $\max_{n\le x}f(n)<\max_{n\le x}F(n)$
for arbitrarily large $x$, so the two maxima are not equal for all large $x$.

[[problems/arithmetic_functions/E0878/claims/2026_11_19_lipkovitz_i|2026_11_19_lipkovitz_i]]: Rivka Lipkovitz's Lean 4 development, registered in the Palomar registry,
claims that $H(x)=\sum_{n<x}f(n)/n$ is asymptotic to $x$ times an explicit sum
over the primes $p\le(\log x)^2$ of weights depending on $\log x$ modulo
$\log p$. Its README and metadata say that OpenAI Codex developed the
argument and the Lean proof.

[[problems/arithmetic_functions/E0878/claims/2026_11_19_lipkovitz_ii|2026_11_19_lipkovitz_ii]]: Does not improve the best known bound ($E(x)\gg x/\log x$, from the primes).
Rivka Lipkovitz's Lean 4 development, registered in the Palomar registry,
claims that the number $E(x)$ of $n<x$ with $f(n)=F(n)$ is asymptotic to a
sum over cofactors of logarithmic integrals. That sum does not determine the
order of growth, so it is not counted as the asymptotic formula the fourth
question asks for.

***
