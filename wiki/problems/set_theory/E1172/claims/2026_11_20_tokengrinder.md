---
name: problems/set_theory/E1172/claims/2026_11_20_tokengrinder
title: Tokengrinder's Lean proofs of the second and third relations and the weaker consistency form
desc: |
  A Lean 4 development published in November 2026 under the name Tokengrinder
  claims proofs under GCH of the second and third relations, which it presents
  as new, and, from a huge cardinal with GCH at and above its target, of the
  consistency of $\omega_2\to(\omega_1+\omega)^2_2$ with GCH, which it presents
  as a formalization of a known result.
authors: []
status: claimed
claim: proved
scope: partial
settles: [second_relation, third_relation, consistency_omega1_omega]
published: 2026-11-20
submitted: 2026-11-22
links:
- url: https://github.com/tokengr1nder/Erdos1172/tree/7f82f613ec0489ed3e73282f3bfe75edddb037aa
  kind: formalization
  date: 2026-11-21
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-11-22-000002&version=1
  kind: record
  date: 2026-11-22
created: 2026-11-25T08:25:05Z
updated: 2026-11-25T11:43:50Z
---

***

**Claim.** The Lean 4 development `tokengr1nder/Erdos1172` (the `formalization`
link, at the commit the registry entry archives) was published on GitHub on
2026-11-20 under the name Tokengrinder, with no real name given. It claims Lean
proofs of three theorems on [[problems/set_theory/E1172/_index|Problem 1172]].
The theorem `Erdos1172.erdos_1172.parts.ii` states that GCH implies
$\omega_3\to(\omega_2+\omega_1,\omega_2+\omega)^2$, the second relation, and
`Erdos1172.erdos_1172.parts.iii` that GCH implies
$\omega_2\to(\omega_1^{\omega+2}+2,\omega_1+2)^2$, the third. In both, GCH is
$2^{\aleph_o}=\aleph_{o+1}$ for every ordinal $o$, and
$\alpha\to(\beta,\gamma)^2$ says that of any two complementary graphs on
$\alpha$ the first has a clique of order type $\beta$ or the second one of order
type $\gamma$, which the repository claims equivalent to the form with
$2$-colorings of pairs. The theorem `Erdos1172.erdos_1172.parts.iv` states that
if $\kappa$ is huge with target $\theta$, given as a $\kappa$-complete, fine and
normal ultrafilter on the subsets of $\theta$ of order type $\kappa$ (Kanamori's
Theorem 24.8), and $2^\mu=\mu^+$ for every cardinal $\mu\ge\theta$, then the
first-order theory ZFC + GCH + $\omega_2\to(\omega_1+\omega)^2_2$ proves no
contradiction. The challenge file defines that theory itself: a first-order
language with $\in$ and symbols for the empty set, pairing, $\omega$, power set
and union, taken from Han and van Doorn's Flypitch library, the ZFC axioms, a
sentence for GCH and a sentence for the relation, with $\omega_1$ and $\omega_2$
given as Hartogs numbers.

The proof of the consistency theorem forces over a Boolean-valued universe from
a vendored Lean 4 port of Flypitch. An Easton-support collapse below $\kappa$
followed by a collapse of $[\kappa,\theta)$ turns $\kappa$ into $\omega_1$ and
$\theta$ into $\omega_2$; the huge embedding lifts to a normal ideal on
$\omega_1$ with a dense basis, from which a partition argument gives the
relation; and GCH in the extension comes from GCH above $\theta$ in the ground
model. The README presents the second and third relations as new results, open
in the literature it cites (the problem list of Baumgartner, Hajnal and
Todorčević, 1993, p. 2, and the surveys of Larson, 2017, and Komjáth, 2025). It
presents the consistency theorem as the first formalization of the relative
consistency result it credits to Laver (1982) and to Foreman and Hajnal (2003),
whose methods it adapts with Kunen's and Shioya's. Laver's paper, as its
[[../library/set_theory/laver_1982_saturated_ideal_omega1/main_theorem|main theorem's page]]
records, states only $2^{\aleph_0}=\aleph_1$ and $2^{\aleph_1}=\aleph_2$ in its
model, where its
[[../library/set_theory/laver_1982_saturated_ideal_omega1/theorem_p177|§ 3 theorem]]
gives the relation, and Komjáth's survey reports Foreman and Hajnal's relation
from CH and an $\aleph_1$-dense ideal on $\omega_1$, without GCH; the formal
theorem states the consistency together with GCH. The repository's PALOMAR.md
says that Tokengrinder directed the targets, the statements, the proof
architecture and the checks, that AI coding agents (OpenAI Codex, and Anthropic
Claude or Google Gemini agents) made substantive mathematical and Lean
contributions, and that its agent reviews and audits are not a claim of
independent human expert review.

**Submission note.** The Palomar registry's description of entry
PALOMAR-2026-11-22-000002, version 1, registered on 22 November 2026 by its
maintainer, listed as Tokengrinder:

> Lean 4 formalization of Parts (ii), (iii), and (iv) of Erdős Problem 1172.
> Parts (ii) and (iii) are new mathematical results proved in ZFC + GCH
> (Cardinal.GCH): ω₃ → (ω₂ + ω₁, ω₂ + ω)² and ω₂ → (ω₁^(ω + 2) + 2, ω₁ + 2)²,
> matching Baumgartner, Hajnal, and Todorčević (1993, p. 2) and the 1999
> Budapest problem booklet [Va99, 7.87] verbatim, both previously open in the
> set-theory literature. Part (iv) gives the first formalization of the known
> relative consistency result (Laver 1982; Foreman-Hajnal 2003) for the ω₁ + ω
> case posed by Erdős and Hajnal (1974, p. 272): relative to a huge cardinal κ
> with target θ (IsHugeWithTarget κ θ, Kanamori Theorem 24.8) and ground GCH at
> and above θ, the first-order theory ZFC + GCH + ω₂ → (ω₁ + ω, ω₁ + ω)²
> (gchPart4Theory) is syntactically consistent; the stronger simultaneous
> all-target question ∀ ξ < ω₂, ω₂ → (ξ)²₂ under GCH remains open and is not
> addressed. For Part (i), erdosproblems.com/1172's cropped-scan binary
> reconstruction is omitted, and the original un-cropped
> Baumgartner-Hajnal-Todorčević (1993, p. 2) countable-color question
> ω₃ → (ω₂ + 2)²_ω under GCH remains open and is not claimed (an unselected
> remark in Erdos1172/CountableNeighborhoodStep.lean notes that our
> countable-color neighborhood ideal on ω₃ recovers the known ω₂ + 1 case
> GCH → ω₃ → (ω₂ + 1)²_ω due to Erdős and Rado, [ErRa56]; [BHT93, Theorem 2.1]).

**Covers.** The second and third relations (the parts `second_relation` and
`third_relation`), claimed under GCH, which the Statement itself assumes for
them, so the claim is not conditional; and the weaker form of the consistency
question (the part `consistency_omega1_omega`), answered yes for
$\omega_2\to(\omega_1+\omega)^2_2$ relative to a huge cardinal with GCH at and
above its target. Both hypotheses are part of the claim: the development does
not derive GCH above the target from a huge cardinal alone, which would need
forcing GCH above the target while keeping the cardinal huge, and no source for
that step is cited here. The stronger alternative the Statement names,
$\omega_2\to(\xi)^2_2$ for every $\xi<\omega_2$ (the part `consistency_all_xi`),
is not addressed; it is the question of
[[problems/set_theory/E1170/_index|Problem 1170]] with GCH added. The first
relation is not covered. The README says that the first relation of the booklet,
cut off in its scan, reads $\omega_3\to(\omega_2+2)^2_\omega$ in the problem
list of Baumgartner, Hajnal and Todorčević and is open; the development states
only the known $\omega_3\to(\omega_2+1)^2_\omega$ under GCH, as a remark outside
its registered theorems.

**Depends on.** Nothing in this wiki: the development is self-contained apart
from Mathlib and its vendored Flypitch files.

**Standing.** Claimed. The registry's record reports Lean v4.35.0-rc2, which the
repository's `lean-toolchain` also pins, with the Mathlib revision that the
repository's manifest pins; the permitted axioms `propext`, `Classical.choice`
and `Quot.sound`; acceptance of the three theorems against a 765-line challenge
file by the kernel checkers nanoda and con-ron; high trust, with the warning
that the challenge exceeds the preferred audit surface; and an automated review
by a language model (`codex:gpt-6-sol`) with a neutral outcome. These are the
registry's reports. The repository's own verification record, of 21 November
2026, reports a fresh build, a kernel replay and acceptance by six checkers. At
the linked commit its 649 Lean files contain no `sorry` except the challenge
file's three placeholders, no `axiom` declaration and no `native_decide`. The
faithfulness of the consistency theorem rests on the challenge file's own
definitions of first-order provability, of ZFC and of the two sentences, which
no independent human reviewer is known to have audited. This corpus has not
built the development, replayed its proofs or audited its statements, so no
`formalized` evidence is listed. The second and third relations are claimed as
new, with no write-up beyond the repository's PROOF.md and no outside review;
searches of arXiv and Hexagon on 2026-11-25 found no paper.
