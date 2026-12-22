---
name: problems/ramsey_theory/E1199/claims/2026_07_19_huang_lian_shao_xiao_xu_zhang
title: An affirmative answer to Owings's question for two colors
desc: |
  Huang, Lian, Shao, Xiao, Xu and Zhang's theorem, formalized by Mira
  Leung, gives for every two-coloring of the natural numbers an infinite
  set $B$ whose sums, doubles included, all have one color.
authors:
- Wen Huang
- Zhengxing Lian
- Song Shao
- Rongzhong Xiao
- Leiye Xu
- Shuhao Zhang
status: accepted
claim: proved
scope: full
evidence:
- formalized
published: 2026-07-19
submitted: 2026-12-09
links:
- url: https://arxiv.org/abs/2607.17333
  kind: preprint
  date: 2026-07-19
- url: https://www.erdosproblems.com/forum/thread/1199
  kind: discussion
  date: 2026-08-01
- url: https://github.com/google-deepmind/formal-conjectures/blob/d5ba143cc2fafd48cc6d5b6320a3aab287c38df7/FormalConjectures/ErdosProblems/1199.lean
  kind: record
- url: https://github.com/hongjin-he/erdos-lean/tree/a48f5d530cc28e50f8580ad17826cb8f89b7d0e3/ErdosLean/Erdos1199
  kind: formalization
  date: 2026-09-18
- url: https://github.com/TheJustinSunPrize/awards/pull/1201
  kind: record
  date: 2026-09-18
- url: https://github.com/miraleung/formal-conjectures-proofs/tree/fe89b6601e7a779f9a0a9832644ef2b1dbdcad17/erdos-1199
  kind: formalization
  date: 2026-12-09
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000064&version=1
  kind: record
  date: 2026-12-09
created: 2026-10-07T05:21:13Z
updated: 2026-12-22T00:51:06Z
---

***

**Claim.** For every partition $\mathbb{N}=C_1\sqcup C_2$ there are
$i\in\{1,2\}$ and an infinite $B\subseteq\mathbb{N}$ with

$$
B+B\subseteq C_i,
$$

where $B+B=\{x+y:x,y\in B\}$ includes the doubles $2x$. This is Theorem 1.1 of
the preprint of Huang, Lian, Shao, Xiao, Xu and Zhang, arXiv:2607.17333 (v1 of
19 July 2026, the date this page is named by; v3 of 29 July 2026), and it is
equivalent to the question of
[[problems/ramsey_theory/E1199/_index|Problem 1199]] (a two-cell partition in
place of a 2-coloring, $B+B$ in place of $A+A$). The library records the
statement on the result page
[[../library/ramsey_theory/huang_2026_affirmative_answer_owings_sumset_question/theorem_1_1|Theorem 1.1]]
of the card
[[../library/ramsey_theory/huang_2026_affirmative_answer_owings_sumset_question/_index|huang_2026_affirmative_answer_owings_sumset_question]].
The preprint's route, as its abstract and Section 2 name it, is topological
dynamics and ultrafilters: the proof of Theorem 1.1 (Section 3, pp. 14--19)
supposes that no infinite $B$ has $B+B$ monochromatic, builds from the given
coloring a second coloring with a thick color class, and applies Hindman's
admissible-partition theorem, Corollary 2.10 of that 1979 paper (the library's
[[../library/ramsey_theory/hindman_1979_partitions_sums_integers_repetition/corollary_2_10|Corollary 2.10]]
page, recorded as
[[problems/ramsey_theory/E1199/claims/1979_07_01_hindman|its own claim page]]),
to reach a contradiction. The same preprint claims the weighted form,
$(m+\ell)B\cup\{mx+\ell y:x,y\in B,x<y\}$ monochromatic for every
$m,\ell\in\mathbb{N}$ (its Theorem 1.6, p. 4), of which Theorem 1.1 is the case
$m=\ell=1$, and asserts (Section 5.3, p. 35) that the three-fold version,
$B+B+B$ monochromatic, fails for some two-coloring. Together with
[[../library/ramsey_theory/hindman_1979_partitions_sums_integers_repetition/theorem_2_4|Hindman's three-cell counterexample]],
Theorem 1.1 makes two the largest number of colors for which the question
has a positive answer.

**Submission note.** Mira Leung registered her formalization of the
preprint's theorem with Palomar on 9 December 2026. The submission date
belongs to the formalization. The entry gives this title and abstract.

> Affirmative Resolution of Owings's Sumset Conjecture (Erdos Problem 1199)
>
> Formal Lean 4 proof of Erdos Problem 1199 (`Erdos1199.erdos_1199` in
> google-deepmind/formal-conjectures), also known as Owings's Sumset Conjecture:
> in every 2-colouring of the natural numbers, there exists an infinite set A
> whose pointwise sumset A + A is monochromatic. Clean-room formalization of the
> Stone-Cech ultrafilter semigroup, affine shift-space, and thick-colour Ramsey
> argument of Huang, Lian, Shao, Xiao, Xu, and Zhang (arXiv:2607.17333).

**Covers.** The two-color question in full. Both formalizations include
the sums of an element with itself.

**Depends on.**
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1199|Leung's Lean proof]]
formalizes the two-color theorem. It reduces a hypothetical counterexample
to one with a color class containing arbitrarily long intervals and rules
out that case.

**Formalization.** Two Lean 4 projects credit the preprint's authors.
[[../library/ramsey_theory/he_2026_erdos_lean/erdos_1199|HongJin HE]]
requires the set to consist of positive integers in `erdos_1199_pos`.
In the prize submission of 18 September 2026 HE reports that the automated
build on Lean `v4.35.0-rc2` found only `propext`, `Classical.choice` and
`Quot.sound`. Mira Leung uses the nonnegative integers and credits Gemini
with assistance. Palomar records a check of her proof with con-ron and
nanoda on Lean `v4.35.0-rc2` on 8 December 2026.

**Dating.** The arXiv record dates v1 to 19 July 2026. HE's prize submission
and Leung's registration establish the dates of the two formalizations
listed above. Leung's commit is dated 8 December, which by itself does not
show when it became public.

**Acceptance.** Plasma AI accepts Theorem 1.1 on Leung's formalization.
On 2026-12-22 Plasma AI rebuilt her registered proof with Lean
`v4.35.0-rc2`. Comparator accepted `Erdos1199.erdos_1199` against
`Challenge.lean`. The
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt_2|kernel replay]]
checked all 20,004 constants in its dependency closure from an empty
environment with only `propext`, `Classical.choice` and `Quot.sound`.
The
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_1199/report|statement review]]
and its
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_1199/grade|independent grade]]
confirm the full two-cell partition result, including all doubles.
Deleting zero preserves infinitude and only removes sums. The check
does not cover HE's development, the written proof, the weighted
generalization or the assertion about three summands.
