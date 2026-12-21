---
name: additive_bases/kohlmeyer_2026_mathematical_scope_proof_erdos_354/universal_counterexample
title: An even interleaving at a root of a polynomial of degree six
desc: |
  Kohlmeyer claims a base between one and two and positive coefficients
  of irrational ratio for which neither sequence has an odd term.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Jensen Kohlmeyer,
[[additive_bases/kohlmeyer_2026_mathematical_scope_proof_erdos_354/_index|Mathematical scope and proof for Erdős 354]],
third statement, construction steps 1–4 and
[`ParameterExistence.lean`](https://github.com/JENW1N/complete-math-solutions/blob/af9feb6c310f5cea035e4ec34400c43fec01817e/proofs/erdos354/ParameterExistence.lean),
`Erdos354Parameters.universal_counterexample`.

**Statement.** The Lean theorem asserts that for some $1<\gamma<2$ and
some $\alpha,\beta>0$ with $\alpha/\beta$ irrational, the interleaving of
$\lfloor\alpha\gamma^n\rfloor$ and $\lfloor\beta\gamma^n\rfloor$ for
$n\ge0$ misses arbitrarily large integers among sums over finite sets of
indices. The note gives a root of
$x^6-x^5-x^4-x^3-x^2-x-1$ in $(1,2)$ as $\gamma$.

**Proof.** Start with six ones and let each subsequent term be the sum of
the last six. The terms are $1\bmod 5$. The note estimates them by
$C\gamma^n$ with error tending to zero, then takes $\eta=C\gamma^N/5$
for sufficiently large $N$. For $j\ge1$ the fractional part of
$\eta\gamma^j$ lies between $3/20$ and $1/4$. With $\alpha=2\eta\gamma$
and $\beta=\alpha(1+\gamma)$, the two floors use twice one such quantity
and twice the sum of two consecutive ones. Both floors are even. The ratio
$1/(1+\gamma)$ is irrational by the rational root theorem.

**Read status.** Claims checked. Read the construction and the theorem
and its use in `FullSolution.lean`. The recurrence proof in Lean has not
been verified here.

## Bears on

- [[../wiki/problems/additive_bases/E0354/_index|Problem 354]] asks about
  bases in $(1,2)$. This example concerns the universal reading.
