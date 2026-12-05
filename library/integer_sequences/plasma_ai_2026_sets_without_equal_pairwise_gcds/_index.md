---
name: integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds
title: Sets without r equal pairwise gcds
desc: |
  Plasma AI's separate Lean development for Problem 535: the conjectured
  upper bound, the limit of the normalized logarithm of f_r(N) as the
  logarithm of the sunflower constant, and three statements on Erdős's
  stronger variant; accepted here on its replayed build and a graded
  statement review.
license: Apache-2.0
created: 2026-12-02T23:16:00Z
updated: 2026-12-05T03:56:21Z
---

# Sets without r equal pairwise gcds

[[integer_sequences/_index|..]]

[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/_index|evidence/]]: The held Lean formalization of the Problem 535 growth-rate results, as its
repository's tree at the pinned commit, with statement-review inputs, the
review record and the script that rebuilds and replays the tree.

[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/growth_rate|growth_rate]]: For r >= 3, f_r(N) <= N^(c/log log N) for large N, and
log f_r(N) log log N / log N tends to log b_r, with b_r the optimal
exponential base for uniform families without an r-sunflower; stated and
proved in the separate Lean formalization.

[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/strong_variant|strong_variant]]: For sets of integers with exactly k prime factors counted with multiplicity
and no r members of common pairwise gcd d with quotients coprime to d, the
largest size H_r(k) is at most (1 + b_r)^k, and its k-th root tends to
1 + b_r; stated and proved in the separate Lean formalization.

***

Plasma AI, *Erdős Problem 535: sets without r equal pairwise gcds*, Lean
formalization in [plasma-ai/erdos-535](https://github.com/plasma-ai/erdos-535).
GitHub reports that the repository has been public since 30 November 2026; the
source version inspected is commit `f71f5b894d008b4ddafe13754b350b7fb3417692`,
of 1 December 2026, of that separate repository. That tree is held in the
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/_index|evidence folder]].

The formalization is Plasma AI's. The source's `formalization.yaml` names a
member of Plasma AI's staff as its author. It records that Plasma AI developed
the Lean formalization with AI agents under human direction: GPT-6.2 Sol and
GPT-6.2 Astra, in Codex, assisted the Lean implementation of the arithmetic
transfers, the port of the vendored sources and the recovery of the build, and
wrote the blueprint from the Lean sources; Claude Opus 5.5 and Claude Fable 5.2,
in Claude Code, were used without a task-by-task record. It says that the models
and frameworks used to find the arguments were not recorded. The README says
that Plasma AI has reviewed the statements internally; the source records no
independent review.

The source declares Apache-2.0 in `formalization.yaml` and includes the license
in `LICENSE`. It vendors three libraries, each in its own directory with its
license file and a provenance README:

- `vendor/OAI/`: the 7,272 modules of OpenAI's Lean library in the import
  closure of its fixed-base sunflower theorem, from
  [openai/math](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6)
  at commit `3344da59991ed94f9ba711217b29c1d760badfa6`, ported to the source's
  toolchain. The provenance README says that upstream attributes the proofs to
  an internal OpenAI model, and that two proofs differ from upstream so that
  each kernel Comparator runs can check them; it records those and every port
  edit. The directory's own `LICENSE` is the Apache License 2.0, which permits
  copies and modified copies with its notices kept.
- `vendor/Lemmata/`: 37 unchanged modules from
  [ZIB-IOL/lemmata](https://github.com/ZIB-IOL/lemmata/tree/a2dd430f283febd755a6ee6932d0b0fdabfb330c)
  at commit `a2dd430f283febd755a6ee6932d0b0fdabfb330c`, which accompany Kirill
  Khoruzhii's *Crossing Decomposition for Subquadratic Noncommutative
  Circuits*. The directory's own `LICENSE` is the Creative Commons Attribution
  4.0 International license, which permits copying and redistribution with
  attribution; its Matrix subdirectory keeps an Apache License 2.0 notice for
  sources adapted there.
- `vendor/FixedPointTheorems/`: 5 modules from
  [harfe/fixed-point-theorems-lean4](https://github.com/harfe/fixed-point-theorems-lean4/tree/770940ddf9878cf61952ed53d910b92bca841838)
  at commit `770940ddf9878cf61952ed53d910b92bca841838`, with OpenAI's
  compatibility patch. The directory's own `LICENSE` is the MIT license, which
  permits copies with its notice kept.

The held archive is a copy on those terms. The source's
`blueprint/port-manifest.tsv` lists each of the 7,314 vendored Lean files with
its upstream repository, commit and path. These notices were read on
2026-12-02.

## Results and scope

Fix $r\ge3$. $f_r(N)$ is the largest size of a subset of $\{1,\ldots,N\}$ with
no $r$ elements whose pairwise greatest common divisors are all equal.
$S_r(m)$ is the largest size of a family of $m$-element sets with no $r$
members whose pairwise intersections are all equal, and
$b_r=\sup_{m\ge1}S_r(m)^{1/m}$. $H_r(k)$ is the largest size of a set of
positive integers with exactly $k$ prime factors counted with multiplicity
with no $r$ members that have a common pairwise greatest common divisor $d$
and quotients by $d$ coprime to $d$, the variant of Erdős's 1973 survey.

The formalization states five theorems. `Challenge.lean` states them using
Mathlib alone, with deliberate proof holes; `Solution.lean` proves them;
`comparator.json` selects them for comparison. They are on two result pages:
the
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/growth_rate|growth rate of $f_r(N)$]]
(`Erdos535.erdos_535`, `Erdos535.erdos_535_sharp`) and the
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/strong_variant|strong variant]]
(`Erdos535.erdos_535.variants.sunflower_strong`,
`Erdos535.erdos_535_strong_sharp`, `Erdos535.erdos_535_strong_explicit`).

The answers are stated through the constant $b_r$. The README says that its
numerical value is a separate question which the project does not address.

## Who proved what

The README's account, which was not checked against the literature here:

- **The conjectured upper bound, $f_r(N)\le N^{c/\log\log N}$, is not Plasma
  AI's.** It follows from Erdős's 1964 reduction and OpenAI's sunflower theorem
  of 24 November 2026, an unrefereed preprint, *An exponential bound for
  sunflowers*, with a Lean proof. Two earlier public Lean files prove it:
  [Lynn Hughes's](https://github.com/LynnAnalytics/math/blob/1d3535fbab74f4366d876be1ef9bb9f937207558/erdos535.lean),
  committed on 25 November 2026, and
  [Kenta Kitamura's](https://github.com/KitaKen1/erdos535-equal-pairwise-gcds/blob/962e156cca56704950f55323579858a332c142f2/lean/Erdos535.lean),
  of 26 November 2026, which also proves the existential bound for the strong
  variant. Both use OpenAI's theorem. Both were read here at their final
  statements and not built.
- **The two limits and the explicit strong bound are Plasma AI's**, the README
  says: $\log f_r(N)\cdot\log\log N/\log N\to\log b_r$,
  $H_r(k)^{1/k}\to1+b_r$, and $H_r(k)\le(1+b_r)^k$ for every $k$. For the first
  limit it credits the lower bound to Abbott's 1966 product construction and
  the upper bound to a sharper cutoff in Erdős's 1964 split into small and
  large primes; the encoding of an integer by its prime-power layers also
  appears in a note of April 2026 by Sunder, Kumrawat and Cheri, which this
  corpus's problem page records.
- **Everything rests on the sunflower bound.** All five theorems use OpenAI's
  Lean proof that a family of $m$-element sets without an $r$-sunflower has at
  most $C^m$ members, for some $C$ depending only on $r$; this makes $b_r$
  finite. The proof is in the vendored modules and is checked by the same
  build. The corpus records that theorem's own claim on
  [[../wiki/problems/set_systems/E0020/claims/2026_11_25_openai|Problem 20]],
  where it is accepted.

The README's novelty sentence reads: "To our knowledge, the two sharp
arithmetic limits and the explicit bound `H_r(k) ≤ (1 + b_r)^k` for every `k`
are new", after a targeted search on 27 November 2026 of public web and
literature indexes and indexed GitHub sources for "Erdős Problem 535", "equal
pairwise gcd", "normalized logarithmic limit", "sunflower root growth" and
"strong optimal base", with checks of Formal Conjectures, Papex, Kitamura's
repository, the OpenAI release and erdosproblems.ai; it adds that the search
covers public, indexed material and readable repository trees. This card
repeats the sentence at its own strength; no search was made here.

## Method and formal evidence

For $f_r(N)$, integers are grouped by their valuations at small primes; within
a group, the intersections of the prime-power layers at large primes encode
the greatest common divisors, so a sunflower bound applies. A product
construction on disjoint blocks of primes gives the matching lower bound. For
the strong variant, one exponent per prime is fixed at random and the
surviving supports are counted by size; products on disjoint sets of primes
remove the polynomial loss, and the lower bound comes from the largest
binomial term in distributing the total exponent over a sunflower-free family
of supports.

The separate project pins Lean and Mathlib to `v4.35.0`, with dependency
revisions in `lake-manifest.json`. Its documented build is
`lake exe cache get` followed by `lake build`. The five intentional holes in
`Challenge.lean` are statement placeholders, not proof evidence. Its
`scripts/StatementCheck.lean` proves that the set of attainable bases is
bounded above, so that $b_r$ is a genuine supremum, and that the supremum
defining $H_r(k)$ is attained.

The
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/replay_receipt|build and replay receipt]]
records the successful pinned build, Comparator's acceptance of all five
theorems against `Challenge.lean`, with `propext`, `Classical.choice` and
`Quot.sound` only, and the empty-environment kernel replay of the five
targets. The
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/grade|graded fresh-context statement review]]
of 2026-12-03 found the five targets faithful to the claim, and found that they
answer the question of Problem 535 in full, in the sense the claim page states.
These records support acceptance of the five results, without a numerical tier.
They do not review the written proofs in the source's `blueprint/`. The checked
closure includes the fixed-base sunflower theorem, in the ported copy in which
two proofs differ from upstream; that concerns that copy, and the Problem 20
claim is assessed on its own page.

Read status: claims checked. The README, `formalization.yaml`,
`Challenge.lean`, `Solution.lean`, `comparator.json`, the dependency
configuration, the three vendored directories' license files and the head of
their READMEs, and the statements and outline of `blueprint/proof.md` were
read on 2026-12-02, and the five statements of `Challenge.lean` were read
clause by clause against the result pages. The proofs were not read line by
line: the kernel is the check of those. That source inspection is separate
from the independent statement review and the mechanical record linked above.

## Bears on

- [[../wiki/problems/integer_sequences/E0535/_index|Problem 535]]: the order of
  $\log f_r(N)$, as $(\log b_r+o(1))\log N/\log\log N$, and the conjectured
  upper bound; the value of $b_r$ is not addressed.
