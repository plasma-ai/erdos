---
name: factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_935
title: "erdos_935_parts_i_and_iii: two bounds on the powerful part of a product"
desc: |
  Mark Vladimir Prizmic claims the eventual $n^{2+\varepsilon}$ bound and
  the zero limit in Problem 935 from OpenAI's Lean abc theorem.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

Let $M=n(n+1)\cdots(n+\ell)$ and let $Q_2(M)$ retain the full power of each
prime occurring at least twice. The Lean theorem
`Unconditional.erdos_935_parts_i_and_iii` states the conjunction

- for every $\varepsilon>0$ and integer $\ell\ge1$,
  $Q_2(M)<n^{2+\varepsilon}$ for all sufficiently large integers $n$,
- for every integer $\ell\ge2$, $Q_2(M)/n^{\ell+1}\to0$ as $n\to\infty$.

**Source.**
[[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|Mark Vladimir Prizmic]],
[Zenodo record 25134529](https://doi.org/10.5281/zenodo.25134529),
[snapshot-2026-12-13](https://github.com/markprizmic1-source/oeis-conjecture-proofs/tree/snapshot-2026-12-13/lean/openai_unconditional/MarkPort),
created 12 December 2026 UTC. In `lean/openai_unconditional/MarkPort/`,
`Unconditional935.lean` takes the type of the conclusion from
`Erdos935Complete.lean`. The latter uses `Erdos367.B 2` from `Erdos935.lean`
on the product over the inclusive interval. The record gives MIT for code
and CC BY 4.0 for text.

## Proof pointer

`OAIAbc.lean` takes the
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|constant form of abc]]
from OpenAI's unrefereed Lean development. `OpenAIAbcBridge.abcWeak`
supplies a positive integer multiplier for each exponent $1+1/(j+1)$,
$j\ge0$, as required by `AbcStatement.AbcInequality`.

For (i), `Erdos935All.lean` splits the factors $(X+i)^{\binom{\ell}{i}}$
by parity of $i$. The products have degree $2^{\ell-1}$ but their
difference has degree at most $2^{\ell-1}-\ell$. Applying abc at $X=n$
bounds the radical of $M$ from below. The proof then uses
$\operatorname{rad}(M)^2Q_2(M)\le M^2$.

For (iii), `Erdos935iii.lean` starts with the upper bound at $\ell=2$ and
$\varepsilon=1/2$. To append the next factor $b$ to the product $a$, it
uses $Q_2(ab)\le Q_2(a)b\gcd(a,b)$ and bounds the gcd in terms of the
block length alone.

**Read status.** Claims checked. The conjunction, the definitions and the
applications of abc were read on 2026-12-20, with the main steps of the
two deductions. The proofs were not verified or built here.

## Bears on

- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] asks for
  the two conclusions in parts (i) and (iii). The file credits van Doorn for
  (ii) and supplies no proof of it.
