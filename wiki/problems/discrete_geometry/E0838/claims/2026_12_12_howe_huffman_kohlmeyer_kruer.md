---
name: problems/discrete_geometry/E0838/claims/2026_12_12_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's limit for convex subsets
desc: |
  Howe, Huffman, Kohlmeyer and Kruer prove that the normalized logarithm
  of the minimum number of convex subsets tends to a positive constant.
  Qin Zhao formalizes the proof in Lean.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: proved
scope: full
evidence:
- formalized
published: 2026-12-12
submitted: null
links:
- url: https://github.com/Ghuffy1/erdos-838
  kind: preprint
  date: 2026-12-12
- url: https://github.com/TheJustinSunPrize/awards/pull/5771
  kind: discussion
  date: 2026-12-12
- url: https://github.com/Drag0ndddd1118/jsp-000694-formalization/tree/1c3a5374356c07bbdb8499d75fa7e12dd324e2fb
  kind: formalization
  date: 2026-12-14
- url: https://github.com/TheJustinSunPrize/awards/pull/5817
  kind: discussion
  date: 2026-12-14
created: 2026-12-20T02:34:48Z
updated: 2026-12-22T03:53:37Z
---

***

**Claim.** For $f(n)$ in
[[problems/discrete_geometry/E0838/_index|Problem 838]],
Howe, Huffman, Kohlmeyer and Kruer prove that
$\log_2 f(n)/(\log_2 n)^2$ tends to a positive constant $c_*$. The
authors share equal credit and acknowledge assistance from ChatGPT and
Codex. Qin Zhao formalized their argument in Lean.

**Covers.** The limit holds along all natural $n$ tending to infinity.
The minimum is over all sets of $n$ points in the plane with no three
collinear. A subset counts if its points are in convex position, even
if its hull contains other points of the set. This answers the limit
question and gives $\log_2 f(n)\sim c_*(\log_2 n)^2$ without evaluating
$c_*$.

**Manuscript.** The limit is the first assertion of
[[../library/discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/theorem_1|Theorem 1]]
of version 1. The second assertion is the one-sided bound
$\log_2 f(n)\le c_*(\log_2 n)^2+O((\log_2 n)^{19/10})$. It is outside
the accepted claim. Both assertions were checked against page 1 of the
PDF. The written proof has not been independently verified here.

**Depends on.** In Zhao's Lean development,
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|part (ii)]]
gives the limit $c$ for natural logarithms. The
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds|bounds on that same limit]]
give $1/(8\ln 2)\le c\le 1/\ln 2$, so $1/8\le c_*=c\ln 2\le1$.
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_i|Part (i)]]
uses positivity to deduce $\ln f(n)\sim c(\ln n)^2$.

**Dating.** Version 1 is dated 12 December 2026. The Justin Sun Prize
submission 5771 was posted at 19:13 UTC that day. Zhao's submission 5817
followed on 14 December.

**Sources examined.** The assessment covered Erdős's 1978 paper, the
authors' version 1, both prize submissions and Zhao's Lean development.
Zhao's own build on Lean `v4.34.1` reported success on 14 December 2026.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt Zhao's
development offline on Lean `v4.34.1`. Comparator accepted all three
targets against Plasma AI's `Challenge.lean`. The
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of each full dependency closure from an empty
environment. Each target type and its statement dependencies matched
the challenge. The only axioms were `propext`, `Classical.choice` and
`Quot.sound`.

A fresh GPT-6 reviewer found
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/evidence/verify/statement_fidelity/report|all three statements faithful]]
to the limit, bounds and leading asymptotic. A distinct GPT-6 grader in
a fresh context
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. The review compared part (i) with the claim and manuscript
extracts. It covers the full limit question and excludes the stronger
error estimate.
