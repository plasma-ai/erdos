---
name: arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths
title: A density criterion for growing interval widths
desc: |
  Plasma AI's separate Lean development for the modified question of Problem
  122: a necessary and sufficient density criterion for the clustering
  property, its failure for omega, Omega, phi, sigma and tau, and two results
  on growth; accepted here on its replayed build and a graded statement
  review.
license: Apache-2.0
created: 2026-12-02T23:15:00Z
updated: 2026-12-05T07:00:01Z
---

# A density criterion for growing interval widths

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/arithmetic_functions_not_clustering|arithmetic_functions_not_clustering]]: The prime factor counts omega and Omega, Euler's totient, the sum of
divisors and the number of divisors each admit a growing width, small
against the function off a set of density zero, with bounded normalized
counts; stated and proved in the separate Lean formalization.

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/_index|evidence/]]: The held Lean formalization of the Problem 122 density criterion, as its
repository's tree at the pinned commit, with statement-review inputs and
this corpus's verification records.

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/slow_growth_and_monotone|slow_growth_and_monotone]]: Below every nondecreasing bound tending to infinity there is a positive
integer-valued clustering function tending to infinity, while no
nondecreasing positive integer-valued function tending to infinity
clusters; stated and proved in the separate Lean formalization.

[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/width_classification|width_classification]]: A nonnegative function clusters, in the growing-width reading of Problem
122, exactly when for every count bound some fixed minimum width and scale
give an obstruction set of positive upper density; stated and proved in the
separate Lean formalization.

***

Plasma AI, *Erdős Problem 122: a density criterion for growing interval
widths*, Lean formalization in
[plasma-ai/erdos-122](https://github.com/plasma-ai/erdos-122), a repository
public since 1 December 2026. The source version inspected is commit
`42262e6487c1194663435bba37e844311d397395` of that separate repository. That
tree is held in the
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/_index|evidence folder]].

The formalization is Plasma AI's. The repository's published
`formalization.yaml`, read on 2026-12-05, names Plasma AI as its author. It
records that GPT-6.2 Sol and GPT-6.2 Astra, in Codex, and Claude Opus 5.5 and
Claude Fable 5.2, in Claude Code, contributed to the research that found the
criterion and the non-clustering proofs, under human direction, and that the
same models produced the Lean statements, the proof development and the
blueprint. The README says that the arguments are Plasma AI's apart from the
inputs it credits, that Plasma AI found the proofs and wrote the Lean
formalization with AI agents, which also ported the vendored libraries, and that
Plasma AI has reviewed the proof internally; the source records no independent
review.

The source declares Apache-2.0 in `formalization.yaml` and includes the license
in `LICENSE`. It vendors two libraries, each in its own directory with its
license file and a provenance README that lists every change:

- `vendor/OAI/`: 792 modules of OpenAI's Lean formalization of the corrected
  short exponential-sum estimates of Matomäki, Radziwiłł and Tao, the import
  closure of one module of
  [openai/math](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6)
  at commit `3344da59991ed94f9ba711217b29c1d760badfa6`, ported to the source's
  toolchain. The provenance README says, as upstream records, that an internal
  OpenAI model produced them. The directory's own `LICENSE` is the Apache
  License 2.0, which permits copies and modified copies with its notices kept.
- `vendor/PrimeNumberTheoremAnd/`: 14 modules of
  [PrimeNumberTheoremAnd](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/tree/c39a751132c88b6e8080b74c74023fd95b3d8be0)
  at commit `c39a751132c88b6e8080b74c74023fd95b3d8be0`, 13 of them through
  OpenAI's compatibility patch, ported likewise. The directory's own `LICENSE`
  is the Apache License 2.0, which permits the copy on the same terms.

The held archive is a copy on those terms. OpenAI's proof imports a third
library that has no license; the README says that the source replaces that
import with independently written proofs of its own, under `Erdos122/Analytic/`,
and vendors none of it. These notices were read on 2026-12-02.

## Results and scope

For a nonnegative real-valued $f$ on the positive integers, a real start $x$
and a width $h$, let $Q_f(x,h)$ count the $n\ge1$ with $x<n+f(n)<x+h$. A width
$F:\mathbb R\to\mathbb R$ is admissible for $f$ if it is positive at positive
starts, tends to infinity, and satisfies $mF(u)\le f(u)$, for every positive
integer $m$, at all large integers $u$ outside one set of natural density
zero. The function $f$ clusters if every admissible width has
$Q_f(x,F(x))/F(x)$ unbounded on every tail of real starts. This is the
property of the modified Statement of
[[../wiki/problems/arithmetic_functions/E0122/_index|Problem 122]], which adds
$F\to\infty$ to the erdosproblems.com wording, in one precise reading.

The formalization states eight theorems. `Challenge.lean` states them using
Mathlib alone, with deliberate proof holes; `Solution.lean` proves them;
`comparator.json` selects them for comparison. They are on three result pages:
the
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/width_classification|criterion]]
(`Erdos122.width_classification`), the
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/arithmetic_functions_not_clustering|five arithmetic functions]]
(`omega_not_clustering`, `big_omega_not_clustering`, `totient_not_clustering`,
`sigma_not_clustering`, `tau_not_clustering`), and the
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/slow_growth_and_monotone|slow-growth and monotone results]]
(`exists_clustering_below`, `monotone_not_clustering`).

The README states what the theorems do not address: the erdosproblems.com
wording without $F(x)\to\infty$, which it calls trivial when read literally with
integer starts; widths required to be monotone; and the existence of the
intervals that Erdős reported for $\tau$ and $\omega$, with which a single
admissible width with bounded ratios is compatible. The widths it builds for
the five functions are at least of the order of the start at the exceptional
starts where they are widened. When no admissible width exists, as for a
bounded $f$, clustering holds vacuously.

## Who proved what

The README's account, which was not checked against the literature here:

- The criterion and the results on growth are Plasma AI's. The README says
  that the failure for nondecreasing shifts follows from the same spacing that
  Erdős, Sárközy and Pomerance observed in 1985, and that the diagonal step
  uses a standard property of sets of density zero.
- The $\omega$ case formalizes Plasma AI's construction of 19 October 2026,
  this corpus's claim
  [[../wiki/theory/number_theory/L34_exceptional_widths_for_omega/_index|L34]].
  The README notes that a theorem of Erdős, Pomerance and Sárközy of 1987 also
  yields the negative conclusion for $\omega$ by another route. The $\Omega$
  case extends the same method with a variance bound of its own.
- The $\phi$ and $\sigma$ cases use periodic approximation of $f(n)/n$; the
  README places them after the distribution laws of Schoenberg and of
  Davenport, Behrend and Chowla and an asymptotic of Dressler.
- The $\tau$ case uses the corrected bound of Matomäki, Radziwiłł and Tao
  (arXiv:1503.05121v3) through OpenAI's Lean formalization. The README says
  that a proposition of Goudout (arXiv:1603.05809v2, Proposition 3(9)) gives a
  shorter prose route to the divisor-count result.
- On the statement: the README says that the conditions of a growing width and
  one exceptional set of density zero were first proposed publicly, as far as
  its authors know, in an open pull request to Formal Conjectures of 28
  September 2026, with definitions that differ from these, and that the
  statement on erdosproblems.ai first appeared on 8 October 2026.

The README's novelty sentence reads: "To our knowledge, the fixed-parameter
density criterion for the growing-width, natural-density-one version of Erdős
Problem 122 is new", after a targeted search on 25 November 2026 of Bloom's
entry, discussion thread and proof-claims tab, erdosproblems.ai, arXiv listings
and indexed full text, scholarly web searches and citations to Goudout's
local-law papers, MathOverflow, the public Lean Zulip archive, and GitHub
repositories and code including Formal Conjectures. This card repeats the
sentence at its own strength; no search was made here, and none of the works
the README cites was opened for this card.

## Method and formal evidence

Both directions of the criterion go through an integer counterexample: integer
widths at integer starts that grow, are small against $f$ off a set of density
zero, and give at most $C$ hits per unit of width at every large start.
Rounding and extension pass between real and integer starts; a diagonal choice
builds a counterexample when every obstruction set for some $C$ has density
zero. The five arithmetic cases each produce an admissible width with bounded
ratios: by variance bounds for $\omega$ and $\Omega$, by periodic approximation
for $\phi$ and $\sigma$, and for $\tau$ by a Fourier majorant with the short
exponential-sum bound on its high frequencies.

The separate project pins Lean and Mathlib to `v4.35.0-rc4`, with dependency
revisions in `lake-manifest.json`. Its documented build is
`lake exe cache get` followed by `lake build`. The eight intentional holes in
`Challenge.lean` are statement placeholders, not proof evidence.

The source metadata reports a successful build of the full development, the
vendored libraries included, the three standard axioms, and Comparator's
acceptance of all eight theorems, with self-assessed review status; it predates
this corpus's checks. The corpus's
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/replay_receipt|build and replay receipt]]
records its own successful pinned build, Comparator and empty-environment kernel
replay of the eight targets. The
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/grade|graded fresh-context statement review]]
found the eight targets faithful to the claim. These records support acceptance
of the eight results, without a numerical tier. They do not review the written
proofs in the source's `blueprint/`. A second graded review, of the claim taken
as an answer to the whole question of Problem 122, found that the targets
answer it in part
([[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/full_scope/grade|grade]]):
the criterion follows from the definitions without any property of $f$ and
decides no function by itself. The claim is recorded as partial.

Read status: claims checked. The README, `formalization.yaml`, `Challenge.lean`,
`Solution.lean`, `comparator.json`, the dependency configuration, the two
vendored directories' READMEs and licenses and the statements and outline of
`blueprint/proof.md` were read on 2026-12-02, and the eight statements of
`Challenge.lean` were read clause by clause against the result pages. The proofs
were not read line by line: the development has about 8,700 lines of Lean of its
own in 41 files beside the vendored modules, and the kernel replay is the check
of those. The written proofs in `blueprint/` are accepted by no check here. That
source inspection is separate from the independent statement review and the
mechanical verification linked above.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0122/_index|Problem 122]]: for the
  modified Statement, read with real locations and one exceptional set of
  density zero, a criterion for the property and its failure for $\omega$,
  $\Omega$, $\phi$, $\sigma$ and $\tau$. The erdosproblems.com wording and the
  intervals Erdős reported are not addressed.
