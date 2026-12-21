---
name: problems/ramsey_theory/E1199/claims/2026_07_19_huang_lian_shao_xiao_xu_zhang
title: An affirmative answer for two colors, claimed in a 2026 preprint
desc: |
  The preprint of Huang, Lian, Shao, Xiao, Xu and Zhang claims that every
  two-coloring of the natural numbers has an infinite set $B$ with $B+B$,
  doubles included, in one color, which is the erdosproblems.com statement. The
  claim is unreviewed and pending.
authors:
- Wen Huang
- Zhengxing Lian
- Song Shao
- Rongzhong Xiao
- Leiye Xu
- Shuhao Zhang
status: claimed
claim: proved
scope: full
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
updated: 2026-10-08T03:54:46Z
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
place of a 2-coloring, $B+B$ in place of $A+A$), so a proof settles the problem
in the affirmative. The library records the statement on the result page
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
$B+B+B$ monochromatic, fails for some two-coloring. With Hindman's three-cell
counterexample, which the problem page records, the claim would make two the
largest number of colors for which the question has a positive answer, "the
exact finite-color threshold" in the preprint's phrase (p. 2).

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

**Depends on.** The result is
[[../library/ramsey_theory/huang_2026_affirmative_answer_owings_sumset_question/theorem_1_1|Theorem 1.1]]
of the preprint. It uses
[[problems/ramsey_theory/E1199/claims/1979_07_01_hindman|Hindman 1979]]
(accepted), Corollary 2.10. The proof's Section 2
preliminaries draw on further references.

**Formalization.** Two Lean 4 projects credit the preprint's authors.
[[../library/ramsey_theory/he_2026_erdos_lean/erdos_1199|HongJin HE]]
requires the set to consist of positive integers in `erdos_1199_pos`.
In the prize submission of 18 September 2026 HE reports that the automated
build found only `propext`, `Classical.choice` and `Quot.sound`.
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1199|Mira Leung]]
uses the nonnegative integers. Removing zero from the infinite set preserves
the conclusion. Palomar records a check with con-ron and nanoda on
8 December 2026.

**Dating.** The arXiv record dates v1 to 19 July 2026. HE's prize submission
and Leung's registration establish the dates of the two formalizations
listed above. Leung's commit is dated 8 December, which by itself does not
show when it became public.

**Standing.** Claimed. No refereed version or independent review was found
in the September 2026 search. Neither Lean development has been rebuilt
or replayed here.
