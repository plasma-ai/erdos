---
name: diophantine_problems/liu_2026_jsp_000778_lean/erdos_936
title: "erdos_936.variants: finiteness for both signs"
desc: |
  Liu's four Lean statements give eventual failure of powerfulness for
  both neighbors of powers of two and of factorials, with no abc premise.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

In [[diophantine_problems/liu_2026_jsp_000778_lean/_index|Liu's development]],
[JSP778.lean](https://github.com/peilinliu66-dev/jsp-000778-lean/blob/feea8bbb7c7da8c7e1cdfee121c4cd037cb5725f/JSP778.lean#L193-L206)
states four theorems in `Erdos936.erdos_936.variants`.
For each sequence $f(n)$ below, `EventuallyNotPowerful` means that for
every sufficiently large natural number $n$, some prime divides $f(n)$
without its square dividing $f(n)$ (definitions at lines 47–60).

- `two_pow_add_one` and `two_pow_sub_one` take $f(n)=2^n+1$ and $2^n-1$.
- `factorial_add_one` and `factorial_sub_one` take $f(n)=n!+1$ and $n!-1$.

These are the four finiteness assertions of
[[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]].

## Proof pointer

At lines 117–120, `eventually_radical_bound` invokes the
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|finite-exception form of abc]]
at $\varepsilon=1/2$. For sufficiently large $X$, a powerful neighbor
forces $X\le\operatorname{rad}(X)^6$. The lemmas `powers_of_two` and
`factorials` rule this out eventually for the two choices of $X$.

**Read status.** Claims checked. The definitions, bound, invocation of abc
and final statements were read on 2026-12-20. No proof was checked here.
