---
name: factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_367
title: "erdos_367_parts_i: the powerful parts of a block"
desc: |
  Mark Vladimir Prizmic claims the $n^{2+o(1)}$ bound for every fixed block
  length in Lean. He applies the corresponding bound for the powerful part
  of the product, using OpenAI's abc theorem.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

For every integer $k\ge1$ there is a function $e:\mathbb N\to\mathbb R$
tending to zero such that for all sufficiently large $n$,

$$
\prod_{n\le m<n+k} B_2(m)\le n^{2+e(n)}.
$$

Here $B_2(m)$ retains the whole power of each prime whose exponent in $m$
is at least two. There is no abc hypothesis in the conclusion
`Unconditional.erdos_367_parts_i`.

**Source.** Mark Vladimir Prizmic, with assistance from Claude,
[Zenodo 25134529](https://doi.org/10.5281/zenodo.25134529), created
12 December 2026 UTC, snapshot dated 13 December. In the
[Lean sources](https://github.com/markprizmic1-source/oeis-conjecture-proofs/tree/snapshot-2026-12-13/lean/openai_unconditional/MarkPort),
`Unconditional935.lean` takes the type of the theorem from
`Erdos367All.lean`, lines 16–21, with `abcInequality` supplied. The
definition `Erdos367.B` is in `Erdos935.lean`. The Zenodo description,
read on 2026-12-20, gives MIT for the code and CC BY 4.0 for the text.
See the
[[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|source card]].

## Proof pointer

Set $K=\max(k,2)$. The extra factors up to length $K$ are at least one.
By `prod_B_le_B_prod` the product of all $K$ powerful parts is at most
the powerful part of $n(n+1)\cdots(n+K-1)$. The proof applies the
[[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_935|bound for Problem 935(i)]],
`Erdos935All.erdos_935_parts_i_of_abc`, with $\ell=K-1$ to bound this by
$n^{2+\varepsilon}$ eventually for each $\varepsilon>0$. The lemma
`littleO_form` supplies a single exponent function.

In `OAIAbc.lean` and `OpenAIAbcBridge.lean` the
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|constant form of OpenAI's abc theorem]]
supplies the hypothesis of this argument. For each $j\ge0$ it takes the
excess exponent $1/(j+1)$ and rounds the real constant up to a positive
integer. No explicit bound for that integer is needed.

**Read status.** Claims checked. The declaration, its inferred statement,
the definition of $B_2$ and the steps from the abc input to the application
of the bound for the whole product were read on 2026-12-20. The imported
proofs were not verified and nothing was built here.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] asks
  for this estimate in its first question. The second asks for a constant
  in place of the factor $n^{e(n)}$.
