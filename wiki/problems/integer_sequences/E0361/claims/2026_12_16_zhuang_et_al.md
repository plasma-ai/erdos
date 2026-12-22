---
name: problems/integer_sequences/E0361/claims/2026_12_16_zhuang_et_al
title: First-order asymptotics for every fixed cutoff
desc: |
  Zhuang, Li, Cai and Yang prove in Lean the leading coefficient for every
  fixed real $c>0$ and its dependence on divisibility. The proof passed
  a rebuild, comparison, kernel replay and graded statement review.
authors:
- Zhong Zhuang
- Shisheng Li
- Haijiao Cai
- Xicheng Yang
status: accepted
claim: proved
scope: partial
evidence:
- formalized
published: 2026-12-16
submitted: 2026-12-17
links:
- url: https://github.com/daizisheng/erdos-361/tree/2f35df02900c07b2cadf7697d6a34383d18d592c
  kind: formalization
  date: 2026-12-16
- url: https://arxiv.org/abs/2612.28414v1
  kind: preprint
  date: 2026-12-17
- url: https://github.com/dyzz/erdos-361/releases/tag/v1.0.0
  kind: formalization
  date: 2026-12-17
- url: https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49966489153
  kind: record
  date: 2026-12-17
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000166&version=1
  kind: record
  date: 2026-12-19
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-12-19-000166-v1.json
  kind: record
  date: 2026-12-19
created: 2026-12-17T10:01:00Z
updated: 2026-12-22T06:16:18Z
---

***

**Claim.** Zhuang, Li, Cai and Yang prove in Lean that
$f_c(n)/n-\Gamma_n(c)\to0$ as $n\to\infty$ for each fixed real $c>0$, where
$f_c(n)$ is the maximum in
[[problems/integer_sequences/E0361/_index|Problem 361]]. For $0<d\le1/2$,
$\Gamma_n(d)$ is the largest of $d/q$, the prime score and the interval
score. Here $q$ is the least positive integer not dividing $n$. The prime
score is the supremum over primes $p\nmid n$ of
$\sum_{j=0}^{p-2}\max(0,d-j/(p-1))/p$. The interval score is the supremum
over positive integers $k$ of the length of
$[0,d]\cap\bigcup_{j\ge1}(j/(k+1),j/k)$. For $1/2<c<1$,
$\Gamma_n(c)=c-1/2+\Gamma_n(1-c)$, and for $c\ge1$, $\Gamma_n(c)=c-1/2$.

This is the first assertion of Theorem 1.1 of their preprint *An asymptotic
formula for subset sums avoiding a prescribed value, with an extremal theorem
on finite abelian groups*, arXiv:2612.28414 (v1, 17 December 2026, 105
pages). The preprint takes the prime score at the least prime not dividing
$n$, which gives the same value by its Lemma 3.1.

**Submission note.** Palomar registered
[PALOMAR-2026-12-19-000166, version 1](https://data.palomar-registry.org/entries/PALOMAR-2026-12-19-000166-v1.json)
on 19 December 2026. The entry identifies the submitter as a maintainer
and gives no account name. The [Palomar workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49966489153)
for submission `7ofq3t21emli` ran on 17 December. The mechanical check passed
with Lean 4.36.0 on [commit `a2727484`](https://github.com/dyzz/erdos-361/tree/a27274845ab5c3d995cc07c37b3219f3b29c5247).
It checked the first-order theorem `Erdos361.Final.erdos361_unconditional`
and the nondivisor lemma `Erdos361.Final.exists_nondivisor`. The entry
gives this abstract.

> For each fixed positive real c, consider subsets of the integers from 1 to
> floor(c n) in which no subset has sum n. The maximum cardinality divided
> by n differs by o(1) from an explicit function of c and the divisibility
> of n. The error tends to zero as n tends to infinity.

**Covers.** A partial answer to
[[problems/integer_sequences/E0361/_index|Problem 361]]. It gives the leading
term of $f_c(n)$ at every fixed real $c>0$. The error is $o(n)$ for each
fixed $c$, with no rate stated, and no exact value of $f_c(n)$ is given. By
the theorem $f_c(n)/n$ converges exactly when $\Gamma_n(c)$ does. For
$c\ge1$ the theorem itself gives $f_c(n)/n\to c-1/2$, since
$\Gamma_n(c)=c-1/2$ does not depend on $n$; for $0<c<1$ it does not itself
say whether $\Gamma_n(c)$ converges.

The preprint also claims $f_c(n)\ge n\Gamma_n(c)-2$ for all $c>0$ and
$n\ge1$ (Theorem 1.1) and, for $0<c<1$, the least period of $\Gamma_n(c)$,
the limit points of $f_c(n)/n$ and its limiting distribution (Corollary 1.3
and the remarks after it). The Lean theorem states none of these. The
preprint's upper bound rests on an extremal theorem for every finite abelian
group (Theorem 1.6). Question 2 of its Section 15 asks whether
$f_c(n)-n\Gamma_n(c)$ is bounded for each fixed $c$.

**Dating.** The [first-order formula](https://github.com/daizisheng/erdos-361/blob/54e552f3dac3390f68ab995af81ef118465a4ebf/README.md)
and [further results](https://github.com/daizisheng/erdos-361/blob/2f35df02900c07b2cadf7697d6a34383d18d592c/README.md)
appeared on 16 December 2026. The arXiv preprint was submitted on 17
December 2026. The
[release](https://github.com/dyzz/erdos-361/releases/tag/v1.0.0) of 17
December identifies the team and credits GPT-6 in Codex. The preprint's
acknowledgments say that the work made extensive use of AI systems
directed by the authors. The `submitted` date uses the workflow start as
an upper bound. The registry gives no separate submission timestamp.

**Acceptance.** Formalized, for the leading term only. On 22 December
2026 Plasma AI rebuilt the development, ran Comparator and replayed
the theorem in an empty kernel environment. The
[[../library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/replay_receipt|receipt]]
records the statement comparison, the three standard axioms in the
theorem and the separate check of the auxiliary nondivisor lemma.
The acceptance covers only `Erdos361.Final.erdos361_unconditional`.

On 17 December 2026 Palomar independently built the development
on Lean `v4.36.0`. Comparator found the statement of
`Erdos361.Final.erdos361_unconditional`, and every definition it reaches, the
same as in `Challenge.lean`. Lean's default kernel, con-ron and nanoda each
accepted the proof, which uses no axioms beyond `propext`, `Classical.choice`
and `Quot.sound`.

An independent reviewer (Claude Fable 5.2) compared the theorem with the
problem's Statement and with the first paragraphs of Claim and Covers above
([[../library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/review|report]],
**refutation-failed**). A distinct grader (Claude Fable 5.2)
[[../library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/grade|passed the report]].
Both worked in fresh contexts on 22 December 2026. The last sentence of the
first Covers paragraph is the grade's replacement for one the review found
imprecise. The [[../library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/_index|record]]
lists the exposures and the grade's rulings on them.

The acceptance does not cover the preprint's further claims. The preprint is
unrefereed.

**Depends on.** The Lean theorem
[[../library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/erdos361_unconditional|Erdos361.Final.erdos361_unconditional]].
