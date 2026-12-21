---
name: diophantine_problems/le_2026_powerful_numbers_adjacent_powers_two_factorials/erdos_936
title: "erdos_936.variants: an integer abc estimate for both signs"
desc: |
  Le claims eventual failure of powerfulness for $2^n\pm1$ and $n!\pm1$
  by bounding a number with a powerful neighbor in terms of its radical.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

In
[[diophantine_problems/le_2026_powerful_numbers_adjacent_powers_two_factorials/_index|Le's Lean development]],
`Solution.lean`, lines 150–163, the theorems `two_pow_add_one`,
`two_pow_sub_one`, `factorial_add_one` and `factorial_sub_one` in
`Erdos936.erdos_936.variants` concern $2^n+1$, $2^n-1$, $n!+1$ and
$n!-1$, respectively. Each states that for all sufficiently large
$n\in\mathbb N$ the term has a prime divisor whose square does not
divide it (`Nat.Full`, `Nat.Powerful` and `EventuallyNotPowerful`, lines
44–56). This covers
[[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]].

## Proof pointer

In `neighbors`, the call `abc_integer_bound Checked.classicalAbc 3` gives
a constant $K$ such that for $x>1$, $y=x\pm1$ and $c=\max(x,y)$,
$c^3\le K\operatorname{rad}(xy)^4$. The input `Checked.classicalAbc`
is OpenAI's
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|constant form of abc]].
If $y$ is powerful, `bound_of_powerful_neighbor` uses
$\operatorname{rad}(y)^4\le c^2$ to get $x\le K\operatorname{rad}(x)^4$.
The lemmas `powers` and `factorials` rule out $2^n\le16K$ and
$n!\le K\,256^n$ for large $n$.

**Read status.** Claims checked. The statements, definitions and steps
above were read on 2026-12-20. The proofs were not verified here.
