---
name: problems/analysis/E0514/claims/1984_12_01_lewis_rossi_weitsman
title: "Lewis, Rossi and Weitsman: a path on which f outgrows every power"
desc: |
  Lewis, Rossi and Weitsman's path theorem for subharmonic functions, applied to
  $\log\lvert f\rvert$, gives every transcendental entire $f$ a path to infinity
  on which $\log\lvert f(z)\rvert/\log\lvert z\rvert\to\infty$, and its
  integral condition bounds the path's length inside $\lvert z\rvert<R$ by
  $O(M(R)^\epsilon)$. Their paper in Ark. Mat. is refereed.
authors:
- John Lewis
- John Rossi
- Allen Weitsman
status: accepted
claim: proved
scope: partial
settles: [path, length]
evidence:
- refereed
published: 1984-12
submitted: null
links:
- url: https://doi.org/10.1007/BF02384375
  kind: paper
  date: 1984-12
- url: https://www.erdosproblems.com/514
  kind: discussion
- url: https://github.com/hongjin-he/erdos-lean/tree/b932841ff3d80f369a5a9308b6b3e88a78dd37ee/ErdosLean/Erdos514
  kind: formalization
  date: 2026-09-18
- url: https://github.com/TheJustinSunPrize/awards/pull/1356
  kind: discussion
  date: 2026-09-18
- url: https://github.com/Svyable/erdos-514
  kind: formalization
- url: https://github.com/Svyable/formal-conjectures/tree/55cbc7cb26a75048238ae11ff586861eb81ea085
  kind: formalization
  date: 2026-12-08
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000043&version=1
  kind: record
  date: 2026-12-08
- url: https://github.com/Svyable/erdos-514-ii-palomar/tree/5c84f9816c5d5ad76bf3079a07ee6b8addbed16e
  kind: formalization
  date: 2026-12-11
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-11-000027&version=1
  kind: record
  date: 2026-12-11
created: 2026-10-07T20:32:50Z
updated: 2026-10-07T21:55:30Z
---

***

**Claim.** The first question of [[problems/analysis/E0514/_index|Problem
514]] has the answer yes. John Lewis, John Rossi and Allen Weitsman, *On
the growth of subharmonic functions along paths*, Ark. Mat. 22 (1984),
no. 1--2, 109--119, doi:10.1007/BF02384375, prove in their Theorem 1 that
for every function $u$ subharmonic in the plane with
$M(r,u)/\log r\to\infty$, where $M(r,u)=\max_{\lvert z\rvert=r}u(z)$, there
is a path $\Gamma$ tending to infinity on which $u(z)/\log\lvert z\rvert
\to\infty$ and $\int_\Gamma e^{-\lambda u}\,\lvert\mathrm{d}z\rvert<\infty$
for every $\lambda>0$. For a transcendental entire function $f$ the
function $u=\log\lvert f\rvert$ is subharmonic with
$\log M(r,f)/\log r\to\infty$, so there is a path $\Gamma$ to infinity
with

$$
\frac{\log\lvert f(z)\rvert}{\log\lvert z\rvert}\to\infty
\quad(z\to\infty\text{ along }\Gamma),
\qquad\text{hence}\qquad
\Bigl\lvert\frac{f(z)}{z^n}\Bigr\rvert\to\infty
\text{ for every }n,
$$

one path serving every $n$. The paper presents Theorem 1 as a generalization of
Huber's Theorem A, one path for each exponent, and of Talpur's Theorem B (M. N.
M. Talpur, *On the growth of subharmonic functions on asymptotic paths*, Proc.
London Math. Soc. (3) 32 (1976), no. 2, 193--198), which already gives, for
every $u$ subharmonic in the plane with $M(r,u)/\log r\to\infty$, a path to
infinity on which $u(z)/\log\lvert z\rvert\to\infty$; so the first question is
already answered by Talpur's theorem with $u=\log\lvert f\rvert$, and this
paper's addition is the integral condition on the same path. The same theorem
settles [[problems/analysis/E0515/_index|Problem 515]], and its claim page
[[problems/analysis/E0515/claims/1984_12_01_lewis_rossi_weitsman|Lewis, Rossi
and Weitsman 1984]] records the statement of Theorem 1 and the paper's
introduction; the deduction above is the case $u=\log\lvert f\rvert$ of the
path-growth clause. Wu's 1985 paper restates the theorem as its Theorem B, the
form in which [[problems/analysis/E0514/claims/2026_04_20_chojecki|Chojecki's
note]] applies it and adds the length estimate the second question asks for.

**Submission note.** Sven Hardy Benson registered the path assertion with
Palomar on 8 December 2026 (PALOMAR-2026-12-08-000043 v1) and the path
with its length bound on 11 December (PALOMAR-2026-12-11-000027 v1).
These are Benson's formalizations of the assertions for entire functions.
The records name the maintainer as submitter without an account name.
Neither records a submission by Lewis, Rossi and Weitsman.

**Covers.** The first question (the part `path`), answered yes, and the
second (the part `length`), answered yes. The paper states no length bound,
but one follows from the integral condition on the same path $\Gamma$. Fix
$\epsilon>0$ and $R>0$. On $\lvert z\rvert\le R$ the maximum principle gives
$\lvert f(z)\rvert\le M(R)$, so $e^{\epsilon u}=\lvert f\rvert^\epsilon\le
M(R)^\epsilon$ there, and the part of $\Gamma$ inside $\lvert z\rvert<R$ has
length

$$
\int_{\Gamma\cap\{\lvert z\rvert<R\}}e^{\epsilon u}e^{-\epsilon u}\,
\lvert\mathrm{d}z\rvert
\le M(R)^\epsilon\int_\Gamma e^{-\epsilon u}\,\lvert\mathrm{d}z\rvert
=O_\epsilon\bigl(M(R)^\epsilon\bigr),
$$

since the last integral is finite. So the initial segment of $\Gamma$ up to
its first exit from $\lvert z\rvert<R$ has length $O(M(R)^\epsilon)$ for
every $\epsilon>0$.
Theorem 1 of
[[problems/analysis/E0514/claims/2026_04_20_chojecki|Chojecki's note]] writes
this deduction out, from Wu's restatement of the theorem. Not covered:
the growth of $f$ along the path in terms of $M(r)$ (the part `growth`).

**Depends on.** Nothing in this wiki: the argument is the paper's own, and
the specialization to $u=\log\lvert f\rvert$ and the length bound are
immediate.

**Acceptance.** Refereed: the paper appeared in Arkiv för Matematik, a refereed
journal. Bloom's catalog labeled the problem OPEN and credits Boas, unpublished,
with the first question. It does not credit this paper, so the page lists no
`reviewed` evidence.

**Dating.** The page is dated by the issue month in the publisher's record
(Crossref), December 1984; the day is a placeholder.

**Formalization.** HongJin HE's
[[../library/ramsey_theory/he_2026_erdos_lean/erdos_514|Lean proof of the path assertion]]
uses Taylor shifts. In his
[submission](https://github.com/TheJustinSunPrize/awards/pull/1356)
of 18 September 2026 HE reports only `propext`, `Classical.choice` and
`Quot.sound` for the theorem. Sven Hardy Benson builds on HE for
[[../library/analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/parts_i|the path assertion]]
in a development registered on 8 December 2026. His separate
[[../library/analysis/benson_2026_erdos_514_total_disk_length_superpolynomial_escape_path/length_variant|length theorem]],
registered on 11 December, adapts the argument of Lewis, Rossi and
Weitsman and bounds the total length inside the disk on one such path.
Palomar reports verification of the two developments on 8 and 10 December
respectively. These are formalizations of the consequences for entire
functions. None was rebuilt or replayed here.
