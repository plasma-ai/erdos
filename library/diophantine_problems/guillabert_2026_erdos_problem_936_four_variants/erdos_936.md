---
name: diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/erdos_936
title: "erdos_936.variants: the four consequences of abc"
desc: |
  Guillabert claims in Lean that for all sufficiently large $n$ none
  of $2^n+1$, $2^n-1$, $n!+1$ and $n!-1$ is powerful.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

[[diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/_index|Guillabert's version 2]],
`Solution.lean`, lines 27–51, namespace `Erdos936.erdos_936.variants`.
The theorems `two_pow_add_one`, `two_pow_sub_one`, `factorial_add_one` and
`factorial_sub_one` assert, respectively, that $2^n+1$, $2^n-1$, $n!+1$
and $n!-1$ are eventually nonpowerful. In each case this means that for
all sufficiently large $n\in\mathbb N$ some prime divides the term to
exponent one, as required by
[[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]].

## Proof pointer

Each proof applies a theorem of `AbcCond.Erdos936` in `Derivations.lean`
to
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|the constant form of abc]],
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul`.
With $x=2^n$ or $n!$, a powerful neighbor $y$ and $c=\max(x,y)$, one
has $\operatorname{rad}(xy)^2\le\operatorname{rad}(x)^2c$. At
$\varepsilon=1/2$, `abc_sq_bound` yields
$c<K^4\operatorname{rad}(x)^6$. This would bound $2^n$ by a constant
or $n!$ by a constant times $4096^n$.

**Read status.** Claims checked. The statements and the definitions of
`EventuallyNotPowerful`, `Nat.Powerful` and `MasserOesterle` were read
on 2026-12-20, with the indicated steps. The proofs were not checked.
