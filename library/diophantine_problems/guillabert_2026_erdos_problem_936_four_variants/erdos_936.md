---
name: diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/erdos_936
title: "erdos_936.variants: the four consequences of abc"
desc: |
  Guillabert proves in Lean that for all sufficiently large $n$ none
  of $2^n+1$, $2^n-1$, $n!+1$ and $n!-1$ is powerful.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T02:47:05Z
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
to the port of OpenAI's proof of
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|the constant form of abc]],
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul`.
This supplies the hypothesis `MasserOesterle` of the four implications.
The final theorems have no abc hypothesis.

Let $x>1$ be $2^n$ or $n!$, and suppose $y=x\pm1$ is powerful. Set
$c=\max(x,y)$. The three positive integers in $\min(x,y)+1=c$ are
pairwise coprime. At $\varepsilon=1/2$ the abc inequality gives
$c<K\operatorname{rad}(xy)^{3/2}$ for a constant $K$ independent of
$n$. Since $\operatorname{rad}(y)^2\le y\le c$,
$\operatorname{rad}(xy)^2\le\operatorname{rad}(x)^2c$. Taking fourth
powers and canceling $c^3$ gives the bound in `abc_sq_bound`,
$c<K^4\operatorname{rad}(x)^6$. As $\operatorname{rad}(2^n)\le2$ and
$\operatorname{rad}(n!)\le4^n$, this would give $2^n<64K^4$ or
$n!<K^4\cdot4096^n$. Both inequalities fail for all sufficiently large
$n$.

**Read status.** Proof verified for the four final theorems. The
statements and definitions in `Challenge.lean` and `Solution.lean`,
the implications in `Derivations.lean` and the abc input in
`OAI/NumberTheory/ABC/Main.lean` were read. The
[[diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 checked each proof and its dependencies. The
[[diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day identifies the four challenge statements with the four
finiteness assertions.

**Bears on.** A single threshold suffices for
[[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]]
by taking the maximum of the four thresholds. The statements specify
no numerical cutoff.
