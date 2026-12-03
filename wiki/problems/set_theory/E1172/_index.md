---
name: problems/set_theory/E1172
title: Problem 1172
desc: |
  Asks whether several partition relations for pairs on the ordinals $\omega_2$
  and $\omega_3$ hold under the generalized continuum hypothesis, or are
  consistent with it.
tags:
- Set theory
- Ramsey theory
status: open
claim: none
parts: [first_relation, second_relation, third_relation, consistency_omega1_omega, consistency_all_xi]
created: 2026-09-04T09:17:27Z
updated: 2026-11-25T11:43:50Z
---

# Problem 1172

[[problems/set_theory/_index|..]]

[[problems/set_theory/E1172/claims/_index|claims/]]: The 2 claim pages of Problem 1172, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Establish whether the following are true assuming the generalised
continuum hypothesis:

$$
\omega_3 \to (\omega_2,\omega_1+2)^2,
$$

$$
\omega_3\to (\omega_2+\omega_1,\omega_2+\omega)^2,
$$

$$
\omega_2\to (\omega_1^{\omega+2}+2, \omega_1+2)^2.
$$

Establish whether the following is consistent with the generalised continuum
hypothesis:

$$
\omega_2\to (\omega_1+\omega)_2^2,
$$

or even $\omega_2 \to (\xi)_2^2$ for all $\xi<\omega_2$.

**Formulation.** The three relations asked under GCH come from the booklet item
[Va99, 7.87]. Its public scan is cut off at the page edge after
"$\omega_3\to(\omega_2$", and the left side of the final relation is cut off
too. An earlier version of the erdosproblems.com page said that the right-hand
sides of the first and final statements were missing from the booklet and might
have been filled in incorrectly. The final statement was later taken from
[ErHa74, p. 272]. None of the erdosproblems.com sources prints the first
relation in full. As printed, the first relation follows from the Erdős–Rado
theorem that the erdosproblems.com remark quotes. Under GCH,
$(2^{\aleph_1})^+=\omega_3\to(\omega_2+1)^2_{\aleph_1}$, so every $2$-coloring
of $[\omega_3]^2$ has a homogeneous set of type $\omega_2+1$, which contains
sets of types $\omega_2$ and $\omega_1+2$. Tokengrinder's README and Palomar
entry report that the problem list of Baumgartner, Hajnal and Todorčević (1993,
p. 2), whose second and third relations match the booklet's word for word,
prints the first relation as $\omega_3\to(\omega_2+2)^2_\omega$ and calls it
open, and the booklet calls all these relations unsolved; that list has not been
read here. Under that reading the first relation is open, so the problem is open
under it whatever the other parts' claims. The standing answers the
erdosproblems.com wording. Its first relation holds; the other two relations and
the consistency of $\omega_2\to(\omega_1+\omega)^2_2$ carry a pending claim, and
the stronger form, $\omega_2\to(\xi)^2_2$ for every $\xi<\omega_2$, has none
(Current assessment below).

**Status.** Open. The erdosproblems.com label was OPEN. The first relation is
settled by an accepted claim, and
[[problems/set_theory/E1172/claims/2026_11_20_tokengrinder|Tokengrinder's
pending claim]] claims the second and third relations and the consistency of
$\omega_2\to(\omega_1+\omega)^2_2$ with GCH. No claim treats the stronger form
the consistency question names, $\omega_2\to(\xi)^2_2$ for every
$\xi<\omega_2$, so the standing derived from the claim pages is open. Under the
reading of the first relation reported from the problem list of Baumgartner,
Hajnal and Todorčević, $\omega_3\to(\omega_2+2)^2_\omega$, that relation is
open, and so is the problem (Formulation above).

**Source.** [erdosproblems.com/1172](https://www.erdosproblems.com/1172),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1172,
https://www.erdosproblems.com/1172.

**References.**

- [ErRa56] Erdős, P. and Rado, R., A partition calculus in set theory. Bull.
  Amer. Math. Soc. (1956), 427-489.
- [ErHa74] Erdős, P. and Hajnal, A., Unsolved and solved problems in set
  theory. Proc. Sympos. Pure Math. 25 (1974), 269-287.
- [Va99] Some of Paul's favorite problems, booklet for the conference "Paul
  Erdős and his mathematics", Budapest, July 1999; item 7.87. Library home:
  [[../library/number_theory/various_1999_some_pauls_favorite_problems/_index|various_1999_some_pauls_favorite_problems]].

**Formalization.** No statement in formal-conjectures. Tokengrinder's Lean
development of the second and third relations and of the consistency of
$\omega_2\to(\omega_1+\omega)^2_2$ with GCH is recorded on
[[problems/set_theory/E1172/claims/2026_11_20_tokengrinder|Tokengrinder 2026]].

## Current assessment

The standing judges the statement above, as erdosproblems.com gave it on
2026-09-04 (page last edited 11 April 2026). Its first relation, as printed,
follows from the Erdős–Rado theorem under GCH; the step is recorded on
[[problems/set_theory/E1172/claims/1956_09_01_erdos_rado|the Erdős–Rado page]],
an accepted partial claim. Tokengrinder's README and Palomar entry report a
second reading of the first relation, $\omega_3\to(\omega_2+2)^2_\omega$, from
the problem list of Baumgartner, Hajnal and Todorčević (1993, p. 2), which has
not been read here; under it the first relation is open, and so is the problem
(Formulation above). For the second relation,
$\omega_3\to(\omega_2+\omega_1,\omega_2+\omega)^2$, and the third relation,
$\omega_2\to(\omega_1^{\omega+2}+2,\omega_1+2)^2$,
[[problems/set_theory/E1172/claims/2026_11_20_tokengrinder|Tokengrinder's pending claim]]
claims Lean proofs under GCH, which it presents as new. The same development
claims a Lean proof that $\omega_2\to(\omega_1+\omega)^2_2$ is consistent with
GCH relative to a huge cardinal with GCH at and above its target, which it
presents as a formalization of the result of Laver and of Foreman and Hajnal
discussed below. No claim treats the stronger form, $\omega_2\to(\xi)^2_2$ for
every $\xi<\omega_2$, the question of Problem 1170 with GCH added, so the
derived standing stays open. This corpus has not built or audited the
development. Komjáth's Problem 10/B
([[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/_index|source card]],
pp. 423--424) asks whether GCH proves $\omega_2\to(\omega_1+\omega)^2_2$, not
whether the relation is consistent. Its commentary records that Erdős and Hajnal
proved $\omega_2\to(\omega_1+n)^2_2$ under CH for finite $n$, and that Hajnal
showed $\omega_2\not\to[\omega_1+\omega]^2_{\omega_1}$ consistent with GCH (both
unpublished; Rebholz derived the second from a gap-2 morass and $\diamond$).
Hajnal's square-bracket relation gives $\omega_2\not\to(\omega_1+\omega)^2_2$,
since a coloring with $\aleph_1$ colors that gives every set of type
$\omega_1+\omega$ all colors gives it both colors of the $2$-coloring that
separates color $0$ from the rest; so GCH does not prove the relation, which the
consistency question allows. Laver's results bear on the consistency question.
Komjáth reports that Laver proved, from a huge cardinal, that GCH is consistent
with an $(\aleph_2,\aleph_2,\aleph_0)$-saturated ideal on $\omega_1$ (Problem
24, p. 431), and that CH with a normal such ideal gives
$\omega_2\to(\omega_1 2+1,\alpha)^2$ for every $\alpha<\omega_2$ (Problem 10/B),
which at $\alpha=\omega_1+\omega$ gives $\omega_2\to(\omega_1+\omega)^2_2$; the
erdosproblems.com commentary on
[[problems/set_theory/E1170/_index|Problem 1170]] credits Laver with the
consistency of $\omega_2\to(\omega_1 2+1,\alpha)^2$ for all $\alpha<\omega_2$,
and Foreman and Hajnal with that of $\omega_2\to(\omega_1^2+1,\alpha)^2$. The
[[../library/set_theory/laver_1982_saturated_ideal_omega1/_index|library card]]
of Laver's paper (Logic Colloquium '80, 1982, pp. 173--180) records that the
ideal of its model is normal, so by the paper's
[[../library/set_theory/laver_1982_saturated_ideal_omega1/theorem_p177|§ 3 theorem]]
the relation holds there, relative to a huge cardinal; but the paper states only
$2^{\aleph_0}=\aleph_1$ and $2^{\aleph_1}=\aleph_2$ in that model, not GCH.
Komjáth reports under Problem 10/B that Foreman and Hajnal (Math. Ann. 325
(2003), 583--623) obtain $\omega_2\to(\omega_1^2+1,\alpha)^2$ for every
$\alpha<\omega_2$ from CH and an $\aleph_1$-dense ideal on $\omega_1$, a
hypothesis without GCH. Tokengrinder's formal theorem adds GCH: it assumes GCH
at and above the huge cardinal's target in the ground model and claims a proof
of GCH in the extension. Neither paper has a claim page here. Baumgartner,
Hajnal and Todorčević, Extensions of the Erdős–Rado theorem (1993, Zbl
0846.03021), prove under CH at $\kappa=\omega_1$ a relation
$\omega_2\to(\omega_1^{\omega+2}+1,(\omega_1+n)_k)^2$ close to the third
relation, which does not settle it. No literature search beyond these sources
and erdosproblems.com is recorded. Searches of arXiv and Hexagon on 2026-11-25
for the problem and for Tokengrinder found no paper.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/set_theory/erdos_1956_partition_calculus_set_theory/_index|erdos_1956_partition_calculus_set_theory]]
- [[../library/set_theory/erdos_1974_unsolved_solved_problems_set_theory/_index|erdos_1974_unsolved_solved_problems_set_theory]]
- [[../library/set_theory/erdos_1974_unsolved_solved_problems_set_theory/question_p272|erdos_1974_unsolved_solved_problems_set_theory / question_p272]]
- [[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/_index|komjath_2025_erdos_hajnal_problem_list]]
- [[../library/set_theory/laver_1982_saturated_ideal_omega1/_index|laver_1982_saturated_ideal_omega1]]
- [[../library/set_theory/laver_1982_saturated_ideal_omega1/main_theorem|laver_1982_saturated_ideal_omega1 / main_theorem]]
- [[../library/set_theory/laver_1982_saturated_ideal_omega1/theorem_p177|laver_1982_saturated_ideal_omega1 / theorem_p177]]

<!-- END problem library links -->
