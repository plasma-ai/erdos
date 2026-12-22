---
name: problems/set_theory/E1171/claims/2026_11_18_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's finite-color partition relation
desc: |
  The authors prove the partition relation for every finite $k$ in ZFC.
  Chan Tin Ping gives a Lean development using a direct argument.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: proved
scope: full
evidence:
- reviewed
published: 2026-11-18
submitted: null
links:
- url: https://hexagonmath.org/2611.00584v1
  kind: preprint
  date: 2026-11-18
- url: https://hexagonmath.org/pdf/2611.00584v1
  kind: preprint
  date: 2026-11-18
- url: https://github.com/ChanTinPing/Erdos_1171_Lean/tree/db35413e3dea5a090affda65308ed557552db420
  kind: formalization
  date: 2026-11-19
- url: https://github.com/TheJustinSunPrize/awards/pull/5605
  kind: discussion
  date: 2026-11-19
created: 2026-12-20T02:33:13Z
updated: 2026-12-22T05:01:40Z
---

***

**Claim.** Howe, Huffman, Kohlmeyer and Kruer prove that for every finite
$k$ each coloring of pairs from $\omega_1^2$ with colors $0,\ldots,k$
gives a color-$0$ homogeneous set of inherited type $\omega_1\cdot\omega$
or a monochromatic triangle in a nonzero color. This answers
[[problems/set_theory/E1171/_index|Problem 1171]]
in ZFC, including $k\ge3$.

**Depends on.**
[[../library/set_theory/howe_et_al_2026_finite_color_partition_relation_omega_1_squared/theorem_1_1|Theorem 1.1]]
of [Hexagon 2611.00584v1](https://hexagonmath.org/pdf/2611.00584v1).
The readers checked the standard forcing and reflection statements
in [Itay Neeman's Spring 2011 notes](https://www.math.ucla.edu/~ineeman/223s.1.11s/223s-spring11-lecture-notes-6-5.pdf),
printed pp. 4 and 9–18. Theorem 1.16, Corollary 1.29 and Facts 2.3–2.4
are used at statement depth. The review checks the application of
§2.1 to a fixed finite fragment and derives the needed cases of
Lemmas 2.13, 2.19 and 3.3. It does not supply the omitted foundational
proofs. No earlier palette result, Martin's axiom or continuum
hypothesis is a premise.

**Scope.** The pairs are unordered. Colors may be unused. The first
$\omega$ rows settle $k=0$. For $k>0$ the category hypothesis used in
§4 is obtained in a Cohen extension in §5. Returning to the ground
model requires only countably many uncountable slices of a color-zero
set. The witnesses for any two chosen vertices have a common finite
extension, so their ground edge is zero. The proof gives no analogous
preservation result for a target of type $\omega_1^2$.

**Acceptance.** Plasma AI accepted the written proof on 22 December
2026 UTC. The independent mathematical reviewer (GPT-6) reported
**refutation-failed** in the
[[problems/set_theory/E1171/claims/evidence/verify/whole_claim/report|whole-claim review]].
A distinct mathematical grader (GPT-6)
[[problems/set_theory/E1171/claims/evidence/verify/whole_claim/grade|graded the report]]
**PASS**. Both worked in separate fresh contexts. They checked the
argument on pp. 1–6, including the passage to a ZFC theorem. The
review reflects a putative counterexample together with the fixed
finite fragment needed for this proof. It assumes no countable
transitive model of all of ZFC.

**Credit.** The four authors acknowledge help from OpenAI's Codex and
AI research agents in developing and checking the argument and
preparing the paper. The Hexagon entry read on 20 December 2026 says
no part was checked and understood by a human.

**Formalization.** Chan Tin Ping's Lean 4.34.1
[development](https://github.com/ChanTinPing/Erdos_1171_Lean/tree/db35413e3dea5a090affda65308ed557552db420)
credits the theorem to the four authors. In
`formalization/jsp-000976/Jsp000976/`, `Theorem.lean` gives
`Jsp000976.erdos_1171` without hypotheses. In `Statement.lean`,
`Statement` quantifies over all natural $k$. Homogeneity ignores the
diagonal in `Sym2`, `typeLT` measures inherited order type, and a positive
color requires a set of cardinality three. The README describes a
different induction, using separate chains for finite sets of requirements
and avoiding forcing. The prize submission credits OpenAI Codex with
assistance on the direct argument and its implementation. The tree has no
license file. No file is held. The Lean statement and closing theorem
were read on 20 December 2026. This development was outside the written
review and has not been built or replayed here.

**Dating.** Hexagon records the first deposit on 18 November 2026. The
manuscript's date of 11 November does not establish an earlier public
posting. The prize submission for Chan's Lean proof opened on 19 November.
