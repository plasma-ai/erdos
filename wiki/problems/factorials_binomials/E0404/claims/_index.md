---
name: problems/factorials_binomials/E0404/claims
desc: The 4 claim pages of Problem 404, one per claimant's result; the problem's standing derives from them.
tags: []
sources: []
created: 2026-10-07T19:40:10Z
updated: 2026-12-23T02:05:00Z
---

# problems/factorials_binomials/E0404/claims

[[problems/factorials_binomials/E0404/_index|..]]

[[problems/factorials_binomials/E0404/claims/1976_01_01_lin|1976_01_01_lin]]: Lin's Bell Laboratories memorandum shows, as erdosproblems.com reports, that
no sum of distinct factorials beginning with $2!$ is divisible by $2^{255}$.
So $f(2,2)\le254$, and the first question has the answer yes at $a=2$, $p=2$.

[[problems/factorials_binomials/E0404/claims/2026_07_07_kitamura|2026_07_07_kitamura]]: Kenta Kitamura's repository computes $f(a,2)$ exactly for every
$1\le a\le256$, and certifies each value by a witness and an exhaustive finite
search. It was prepared with Codex 5.5, ChatGPT 5.5 Pro and Claude Code (Fable
5).

[[problems/factorials_binomials/E0404/claims/2026_07_08_kitamura|2026_07_08_kitamura]]: Kenta Kitamura's companion repository computes exact values of $f(a,p)$ for
some pairs with $p=3,5,7,11,13$, such as $f(3,3)=3$. It was prepared with
Codex, ChatGPT and Claude Code (Fable 5).

[[problems/factorials_binomials/E0404/claims/2026_12_22_wang|2026_12_22_wang]]: Ethan Cheung Wang formalizes in Lean 4 an unconditional power-saving zero
measure bound at $p=2$ ($|K_2^{(M)}|/2^M \le M^{-1/5000}$, density-1
finiteness of $f(a,2)$), a Cantor-space embedding, uncountability, and lower
Minkowski dimension $\underline{\dim}_B(K_2) \ge (\log_2 6)/4$ for $K_2$,
nowhere-denseness of $K_p$ for all primes $p$, unconditional superpolynomial
fixed-start bounds on $1 \le a \le p - p^{9/10} - 1$, the two-sided $p$-adic
phase transition, and multi-row and transfer-operator reductions toward
Question 3.

***
