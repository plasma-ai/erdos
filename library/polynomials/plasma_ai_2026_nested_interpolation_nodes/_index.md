---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes
title: Nested interpolation nodes
desc: |
  Plasma AI's separate Lean development proving that, for the prefixes of
  every sequence of distinct nodes in [-1, 1], the excess of the Lebesgue
  function over (2/pi) log n is unbounded on a comeager set, and, from a
  vendored array theorem, the almost-everywhere limsup bound; both checked here
  by kernel replay and graded statement reviews.
license: Apache-2.0
created: 2026-12-02T23:06:00Z
updated: 2026-12-07T22:41:48Z
---

# Nested interpolation nodes

[[polynomials/_index|..]]

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/_index|evidence/]]: The held Lean formalization of the Problem 1132 nested-node theorem, as its
repository's tree at the pinned commit, with statement-review inputs and
this corpus's verification records.

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/nested_sharp_limsup|nested_sharp_limsup]]: For the prefixes of every sequence of distinct nodes in [-1, 1], the limsup
of L_n(x)/log n is at least 2/pi for almost every x in (-1, 1); compiled in
the separate Lean formalization as a specialization of an earlier array
theorem, and checked here against a statement file of the corpus's own.

[[polynomials/plasma_ai_2026_nested_interpolation_nodes/nested_unbounded_excess|nested_unbounded_excess]]: For the prefixes of every sequence of distinct nodes in [-1, 1], the excess
of the Lebesgue function over (2/pi) log n is unbounded above at every point
of a comeager subset of (-1, 1); stated and proved in the separate Lean
formalization.

***

Plasma AI, *Erdős Problem 1132: nested interpolation nodes*, Lean formalization
in [plasma-ai/erdos-1132](https://github.com/plasma-ai/erdos-1132), a repository
public since 1 December 2026. The source version inspected is commit
`62bb47d2a37462e6416a67465f900bfda8cbbb60` of that separate repository. That
tree is held in the
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/_index|evidence folder]].

The formalization is Plasma AI's. The repository's published
`formalization.yaml`, read on 2026-12-05, names Plasma AI as its author. It
records that AI agents found the nested-node argument for Plasma AI, without
Lean, using GPT-6.2 Sol and GPT-6.2 Astra in Codex and Claude Opus 5.5 and
Claude Fable 5.2 in Claude Code; that GPT-6.2 Sol and GPT-6.2 Astra produced the
Lean formalization in Codex under human direction; and that Claude Opus 5.5 and
Claude Fable 5.2 prepared and reviewed the documentation and metadata. The
README says that Plasma AI found the proof of the first theorem and wrote the
Lean formalization with AI agents, which also ported the vendored library, and
has reviewed the proof internally; the source records no independent review.

The source declares Apache-2.0 in `formalization.yaml` and includes the license
in `LICENSE`; its README says that everything outside the vendored directory,
the blueprint and the companion paper included, is under that license. It
vendors one library, under `vendor/Anonymous1132/`: 88 Lean modules from the
archive `erdos-1132-lean.zip` of *Sharp pointwise bounds for Lebesgue
functions*, version 9 of 7 September 2026
([DOI 10.5281/zenodo.22646508](https://doi.org/10.5281/zenodo.22646508)), which
the deposit credits to Anonymous, ported to the source's toolchain. That
directory's own `LICENSE` is the Creative Commons Attribution 4.0 International
license, which permits copying and redistribution with attribution, and its
README gives the attribution and lists every change. The held archive is a copy
on those terms. These notices were read on 2026-12-02.

## Results and scope

For a sequence $x_1,x_2,\ldots$ of distinct points of $[-1,1]$, let $L_n(x)$ be
the Lebesgue function of its first $n$ terms, the sum of the absolute values of
their Lagrange basis polynomials at $x$. The formalization's compared target,
`Erdos1132.nested_unbounded_excess`, states that for every such sequence the
set of $x\in(-1,1)$ with

$$
\limsup_{n\to\infty}\Bigl(L_n(x)-\frac2\pi\log n\Bigr)=+\infty
$$

is comeager in $(-1,1)$. `Challenge.lean` states it using Mathlib alone, with a
deliberate proof hole; `comparator.json` selects it for comparison against the
proof in `Solution.lean`.

The default build also compiles `Erdos1132.nested_sharp_limsup`, in
`Erdos1132/SecondQuestion.lean`: for every such sequence,
$\limsup_n L_n(x)/\log n\ge2/\pi$ for Lebesgue-almost every $x\in(-1,1)$. It
specializes to the prefixes of a sequence the array theorem
`Anonymous1132.ae_lebesgue_limsup` of the vendored archive. It is outside the
tree's Comparator selection, so this corpus checks it against a statement file
of its own, written from Mathlib alone and held as
`evidence/assets/comparator/SecondQuestionChallenge.lean`.

Both statements concern the first $n$ terms of one sequence. Neither addresses
triangular arrays whose rows are chosen independently, the setting of Erdős's
papers. The project's `blueprint/sublogarithmic_excess.md` states a further
strengthening in prose; the README says it is outside the Lean development.

## Who proved what

The first theorem is Plasma AI's, by its README, apart from the local estimates
it credits: the local density estimates of Theorem 4.1 of Tao's *Local
Bernstein theory, and lower bounds for Lebesgue constants*
([[polynomials/tao_2026_local_bernstein_theory_lower_bounds_lebesgue/_index|card]]),
whose part (i) proof Tao credits to Nat Sothanaphan, and the interpolation
definitions and the local density, quadrature, Riesz differentiation,
interpolant and jump energy estimates of the vendored archive. The README's
novelty sentence reads: "To our knowledge, the universal nested unbounded-excess
theorem and its consequence with the absolute constant `C = 0` are new", after
a targeted search on 25 November 2026 of Bloom's entry and discussion, Erdős
Problems AI, the prior mathematical and Lean work it cites, arXiv and Tao's
indexed citations, public GitHub repositories and formalization collections,
the public Lean Zulip archive, MathOverflow, and web indexes. This card repeats
the sentence at its own strength; no search was made here.

The second theorem is not Plasma AI's. It is the almost-everywhere bound of
Qiyuan Gu's claim of 5 September 2026 for arbitrary triangular arrays
([[../wiki/problems/polynomials/E1132/claims/2026_09_05_gu|claim page]]), whose
Lean archive the source vendors; the README says that the archive's own checks
already prove the nested case, and that `nested_sharp_limsup` applies the
vendored array theorem to prefix rows.

The README also describes earlier work that was not opened here: Erdős's papers
of 1958, 1961 and 1968 and the conference booklet, for the absolute-constant
reading of the first question; Erdős and Vértesi (1981); a preprint of Pouchol
on Leja sequences; and two proof notes by others. The problem page records the
sources this corpus holds.

## Method and formal evidence

The proof of the first theorem assumes an eventual bound
$L_n(x)\le\frac2\pi\log n+C$ throughout an interior interval. Positive local
density gives two nodes that stay the endpoints of a fixed interval in all late
rows. A weighted energy estimate and a rigidity statement for rescaled
interpolants give statistics for the gaps between the nodes of a row in that
interval; a comparison of the local densities of rows $n$ and
$\lfloor(1+\varepsilon)n\rfloor$ and a count of insertions into gaps show that
nested rows cannot keep those statistics. A Baire category argument turns the
resulting local exceedances into a comeager set.

The separate project pins Lean and Mathlib to `v4.35.0`, with dependency
revisions in `lake-manifest.json`. Its documented build is
`lake exe cache get` followed by `lake build`. The intentional hole in
`Challenge.lean` is a statement placeholder, not proof evidence.

The source metadata reports a successful build, the three standard axioms,
Comparator's acceptance and self-assessed review status; it predates this
corpus's checks. The corpus's
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/replay_receipt|build and replay receipt]]
records its own successful pinned build, Comparator and empty-environment kernel
replay of the compared target, and that the second theorem compiled with the
same three axioms. The
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/grade|graded fresh-context statement review]]
found the compared target faithful to the claim. The
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/replay_receipt_2|second receipt]]
records Comparator's check of the second theorem against the corpus's own
statement file and its empty-environment kernel replay, and a
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity_2/grade|second graded review]]
found it faithful to the second question for the prefixes of a sequence and to
part (ii) of Gu's claim read for such rows. These records support acceptance of
the first theorem as Plasma AI's claim and of the second as Gu's, without a
numerical tier. The Palomar registry also rebuilt this commit in its sandbox and
ran Comparator against `Challenge.lean`; the Lean and nanoda kernels accepted
the compared target with the three standard axioms (entry
PALOMAR-2026-12-03-000010, version 1). That run did not compare the second
theorem. The
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/registry_record|registry record]]
states what that run checked; it and the source metadata's own Comparator runs
are reported there, not counted.

Read status: claims checked. The README, `formalization.yaml`, `Challenge.lean`,
`Solution.lean`, `comparator.json`, the dependency configuration, the vendored
directory's README and license, the statement of `Erdos1132/SecondQuestion.lean`
and the statement and outline of `blueprint/nested_nodes.md` were read on
2026-12-02, and the statement of `Challenge.lean` was read clause by clause
against the result page. The proofs were not read line by line: the kernel
replay is the check of those. The written proofs in `blueprint/` and `paper/`
are accepted by no check here. That source inspection is separate from the
independent statement review and the mechanical verification linked above.

## Bears on

- [[../wiki/problems/polynomials/E1132/_index|Problem 1132]]: the first
  question, read with one absolute constant for every sequence, is answered
  yes with the constant $0$; the second question's bound for the prefixes of a
  sequence is proved from the earlier array theorem, the evidence on which
  Gu's claim is accepted.
