---
name: problems/analysis/E0513/claims/2026_11_18_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's sharp maximum-term constant
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim an exact value for $B$, about
  $0.58507882$, attained in the He–Tang family. Chaudhary identifies a
  residue classification in §9.2 for which he gives a correction.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: answered
scope: full
published: 2026-11-18
submitted: null
links:
- url: https://hexagonmath.org/abs/2611.00583v1
  kind: preprint
  date: 2026-11-18
- url: https://hexagonmath.org/pdf/2611.00583v1
  kind: preprint
  date: 2026-11-18
- url: https://github.com/ChanTinPing/Erdos_513_Lean/tree/8e1cd10237c99ef3b5afeda306f8eeff10f44761
  kind: formalization
  date: 2026-11-26
- url: https://github.com/TheJustinSunPrize/awards/pull/5640
  kind: discussion
  date: 2026-11-26
created: 2026-12-20T02:34:48Z
updated: 2026-12-20T02:34:48Z
---

***

**Claim.** Howe, Huffman, Kohlmeyer and Kruer claim that the greatest
liminf in [[problems/analysis/E0513/_index|Problem 513]] is $B=1/A_*$,
where $A_*=\sqrt{R(q_*,t_*,1)}$ and $(q_*,t_*,y_*)$ is the unique
solution of their equations (1.1) in the box (1.2). They claim
$1.70917142<A_*<1.70917143$ and attainment by the He–Tang series with
$K=1/q_*$ and phase $e(t_*)$. Their $Q(f)$ takes the limsup of the
reciprocal ratio, so $Q(f)^{-1}$ gives the required liminf even when
$Q(f)=\infty$.

**Depends on.**
[[../library/analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem/theorem_1_1|Theorem 1.1]]
states the equations, the box and the optimum. Section 2 derives the
[[../library/analysis/he_2026_generalizing_clunie_hayman_construction_erdos_maximum/theorem_2_8|He–Tang formula]]
for the candidate. The universal bound uses local comparisons for gaps
between indices of maximal terms, including finite arithmetic checks.

**Correction.** In §9.2, p. 15, the same-sign relation $u+2v=0$ modulo
$E$ is treated as giving an arithmetic progression.
[[problems/analysis/E0513/claims/2026_11_26_chaudhary|Chaudhary]]
points to $u=1,v=6$ modulo $13$, where none of $0,1,6$ is a midpoint
of the other two. His correction reduces this branch to the sparse
pattern $\{0,v,3v\}$.

**Formalization.** On 26 November 2026 Chan Tin Ping submitted an
AI-assisted Lean development with
[[../library/analysis/chan_2026_erdos_problem_513_lean/exact_value_claim|the exact theorem]]
and
[[../library/analysis/chan_2026_erdos_problem_513_lean/canonical_exact_attained|the formal-conjectures version]].
The submitter's log reports only `propext`, `Classical.choice` and
`Quot.sound` for both. Chaudhary reports in Justin Sun Prize submission
[#5641](https://github.com/TheJustinSunPrize/awards/pull/5641)
that Chan's source also addresses the §9.2 issue. Chaudhary's own
formalization and correction are recorded on his claim page.

**Dating.** Hexagon dates the initial deposit by Liam Kruer to 18 November
2026. The date printed on the paper is 17 November.

**Standing.** Claimed. The preprint reports AI assistance with the proof
and writing. It is unrefereed, and neither the argument nor its numerical
certificates have been verified here. Neither Lean proof was replayed here.
