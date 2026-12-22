---
name: integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value
desc: |
  Zhuang, Li, Cai and Yang give the leading term of the largest subset of
  {1, ..., floor(cn)} with no subset summing to n, at every fixed real
  c > 0 (Problem 361), with a Lean proof of that asymptotic formula. The
  Lean theorem passed a rebuild, comparison and kernel replay here.
license: CC-BY-4.0
created: 2026-12-22T03:35:36Z
updated: 2026-12-22T06:16:32Z
---

# integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value

[[integer_sequences/_index|..]]

[[integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/erdos361_unconditional|erdos361_unconditional]]: For every fixed real c > 0, the largest size of a subset of
{1, ..., floor(cn)} with no subset summing to n, divided by n, differs from
an explicit function of c and the divisibility of n by an error that tends
to zero.

[[integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/_index|evidence/]]: The source archive, statement review, grade and kernel replay for the
leading term of Zhuang, Li, Cai and Yang's formula in Problem 361.

***

Zhong Zhuang, Shisheng Li, Haijiao Cai and Xicheng Yang, *An asymptotic
formula for subset sums avoiding a prescribed value, with an extremal theorem
on finite abelian groups*,
[arXiv:2612.28414v1](https://arxiv.org/abs/2612.28414v1), 17 December 2026,
105 pages. The arXiv version prints the license CC BY 4.0 (read 2026-12-22).
No file of the preprint is held.

**Digest.** Let $f_c(n)$ be the maximum in
[[../wiki/problems/integer_sequences/E0361/_index|Problem 361]]. Theorem 1.1
has two assertions: $f_c(n)=n\Gamma_n(c)+o(n)$ for every fixed real $c>0$, with
an explicit $\Gamma_n(c)$, and $f_c(n)\ge n\Gamma_n(c)-2$ for all $c>0$ and
$n\ge1$. The lower bound comes from three constructions. The upper bound uses an
arithmetic removal lemma to pass to closed additive families over a finite
cyclic group, and then an extremal theorem for every finite abelian group
(Theorem 1.6), proved by induction on the order of the group. For $0<c<1$,
Corollary 1.3 gives the least period of $\Gamma_n(c)$ in $n$ and the limiting
distribution of $f_c(n)/n$.

**Lean developments.** The preprint and the registry entry name two.

- [`dyzz/erdos-361`](https://github.com/dyzz/erdos-361/tree/a27274845ab5c3d995cc07c37b3219f3b29c5247)
  at commit `a27274845ab5c3d995cc07c37b3219f3b29c5247`, on Lean `v4.36.0` and
  Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, under the Apache License
  2.0 (its `LICENSE`, read 2026-12-22). It proves the first assertion of Theorem
  1.1 as
  [[integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/erdos361_unconditional|Erdos361.Final.erdos361_unconditional]].
  Its README says that the other assertions of the preprint are outside its
  checked statements.
- [`daizisheng/erdos-361`](https://github.com/daizisheng/erdos-361/tree/5b5bfaf57d3d5776b5a2466ebcf630b7050a56e2)
  at commit `5b5bfaf57d3d5776b5a2466ebcf630b7050a56e2`. Section 16 of the
  preprint says that it proves both assertions of Theorem 1.1, Corollaries 1.2
  and 1.3 and Theorem 1.6. It was not examined here.

**Read status: claims checked.** The Lean theorem and every definition it uses
were read at the first commit above and compared with Theorem 1.1 and Section 16
of the preprint. The proof of the first assertion was checked in Lean.

## Standing

The theorem `Erdos361.Final.erdos361_unconditional` is accepted on
the rebuild, Comparator check and kernel replay of 22 December 2026
and the graded statement review below. The
[[integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/replay_receipt|receipt]]
records the empty-kernel replay and the exact three axioms in the proof.
The auxiliary nondivisor lemma uses only two of them and is outside this
acceptance. The check covers no other assertion of the preprint and
confers no tier.

- The Palomar registry's entry
  [PALOMAR-2026-12-19-000166, version 1](https://data.palomar-registry.org/entries/PALOMAR-2026-12-19-000166-v1.json)
  and its
  [mechanical report](https://data.palomar-registry.org/evidence/PALOMAR-2026-12-19-000166-v1/a5ff716a5d488b28bea40b83dd416f6ec4dae83eff0e4c64637d3a2468d9005b/mechanical-report.json),
  both read on 2026-12-22, cover `dyzz/erdos-361` at commit
  `a27274845ab5c3d995cc07c37b3219f3b29c5247`. Palomar built it on Lean `v4.36.0`
  on 17 December 2026. Comparator found the theorem's statement, and every
  definition the statement reaches, the same in the development as in
  `Challenge.lean`, and no axioms beyond `propext`, `Classical.choice` and
  `Quot.sound`. Lean's default kernel, con-ron and nanoda each accepted the
  proof. The report's `errors` and `warnings` lists are empty.

That record covers the proof. It does not say what the statement means for the
problem. The registry's automated review, whose outcome is "neutral", is not
relied on here.

A [statement review](evidence/verify/statement_fidelity/_index.md) of 2026-12-22
compared the theorem with the problem, the result page and the claim page. Its
verdict is refutation-failed, and a distinct grader passed it. Both are
instances of Claude Fable 5.2, each in its own fresh context. The review covers
the statement only. The grade ordered one sentence of the claim page's Covers
replaced, and the page carries the replacement word for word.

The reviewer and the grader each had three general instruction files in context.
The reviewer also saw its operating instructions, two folder listings and the
comments in the Lean files. The grade rules all of these immaterial. The grader
did not see the operating instructions and ruled on the report's account of them.
To check the extracts, the grader read the three reviewed pages in full, with
their standing text and other claimants' results. It states that its finding uses
none of that text.

## Bears on

- [[../wiki/problems/integer_sequences/E0361/_index|Problem 361]]: the leading
  term of the maximum at every fixed real $c>0$, recorded on
  [[../wiki/problems/integer_sequences/E0361/claims/2026_12_16_zhuang_et_al|the claim page]].
