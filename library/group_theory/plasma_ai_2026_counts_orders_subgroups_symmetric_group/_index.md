---
name: group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group
title: Counts and orders of subgroups of the symmetric group
desc: |
  Plasma AI's separate Lean development proving that the number of subgroups
  of S_n is asymptotic to Sarid's leading term and that the order of a
  uniformly random subgroup obeys a Gaussian law; accepted here on its
  replayed build and a graded statement review.
license: Apache-2.0
created: 2026-12-05T05:46:45Z
updated: 2026-12-05T10:40:20Z
---

# Counts and orders of subgroups of the symmetric group

[[group_theory/_index|..]]

[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/count_asymptotic|count_asymptotic]]: The number of subgroups of S_n divided by Sarid's leading term L_n tends to
1, and is eventually at least (1 - delta) L_n with no upper count; stated
and proved in the separate Lean formalization.

[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/_index|evidence/]]: The held Lean formalization of the Problem 1162 count asymptotic and order
laws, as its repository's tree at the pinned commit, with statement-review
inputs and this corpus's verification records.

[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/order_concentration|order_concentration]]: For a uniformly random subgroup H of S_n, log_2 |H| / n tends to 3/8 in
probability; stated and proved in the separate Lean formalization as a lower
count and as a consequence of the count asymptotic.

[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/order_gaussian_law|order_gaussian_law]]: For a uniformly random subgroup H of S_n, (log_2 |H| - mu_n)/sigma_n
converges in distribution to the standard normal law, with explicit mu_n
and sigma_n; stated and proved in the separate Lean formalization with a
lower-count form and a conditional form.

***

Plasma AI, *Erdős Problem 1162: counts and orders of subgroups of the symmetric
group*, Lean formalization in
[plasma-ai/erdos-1162](https://github.com/plasma-ai/erdos-1162), a repository
public since 5 December 2026. The source version inspected is commit
`06da04c85f98077d6ae3e5393f5b7a9915169efa` of that separate repository,
committed on 2026-12-05 at 04:45:03 UTC and the only commit of its history.
That tree is held in the
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/_index|evidence folder]]
as `evidence/assets/erdos_1162_formalization.tar.gz`, made by `git archive` of
that commit and `gzip -n`. The archive holds the commit's 1,156 tracked files
and leaves out only the Git history; the dependencies are fetched at the
revisions of its `lake-manifest.json`.

The formalization is Plasma AI's. The source's `formalization.yaml` names
members of Plasma AI's staff as its author and maintainers. It records that
GPT-6.2 Sol, in Codex, Qwen4 Max, in OpenCode, and Claude Opus 5.5, in Claude
Code, helped find the proof of the order law; that GPT-6.2 Sol and GPT-6.2
Astra, in Codex, contributed to the Lean formalization of the counting
asymptotic and the order law under human direction; and that Claude Opus 5.5,
in Claude Code, contributed to the Lean formalization, literature search,
documentation and verification under human direction, and Claude Fable 5.2 to
documentation and metadata. The README says that Plasma AI found the proof of
the order law with AI agents, wrote the Lean formalization with AI agents and
has reviewed the proof internally; the source records no independent review.
The source declares Apache-2.0 in `formalization.yaml` and includes the license
in `LICENSE`. It vendors no library. These notices were read on 2026-12-05.

## Results and scope

Let $s_n$ be the number of subgroups of the symmetric group $S_n$, each subgroup
counted once, so that conjugate subgroups count separately. Put
$R=\lfloor n/2\rfloor$ and $\varepsilon=n-2R$, let $G_R$ be the number of
subspaces of $\mathbb F_2^R$, and let

$$
M_n=n!\,G_R\,[y^R]\,(1+y/6)^{\varepsilon}\exp\!\left(\frac y2+\frac{y^2}6+\frac{y^4}{384}\right),
$$

the leading term $L_n$ of Amir Sarid's manuscript. For $n\ge2$ let $r_n$ be the
positive root of $R=r/2+r^2/3+r^4/96$, and put $\mu_n=3R/4+r_n^2/24-r_n/8$ and
$\sigma_n=r_n/\sqrt{24}$. For $H$ chosen uniformly from the subgroups of $S_n$
the formalization states:

- $s_n/M_n\to1$
  ([[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/count_asymptotic|count asymptotic]]);
- $(\log_2|H|-\mu_n)/\sigma_n$ converges in distribution to the standard normal
  law, as convergence of the distribution function at every real threshold
  ([[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/order_gaussian_law|Gaussian order law]]);
- three lower bounds proved without an upper count: eventually $s_n$ is at
  least $(1-\delta)M_n$, the number of subgroups at or below a standardized
  threshold $t$ is at least $(\Phi(t)-\delta)M_n$, and the number with
  $|\log_2|H|/n-3/8|<\varepsilon$ is at least $(1-\delta)M_n$, for every fixed
  $\delta>0$ and $\varepsilon>0$;
- two conditional forms: if $s_n/M_n\to1$, then the Gaussian order law holds
  and $\log_2|H|/n\to3/8$ in probability
  ([[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/order_concentration|concentration at 3/8]]).

`Challenge.lean` states these seven targets using Mathlib alone, with
deliberate proof holes; `Solution.lean` supplies
`Erdos1162.subgroup_count_asymptotic`, `Erdos1162.subgroup_order_gaussian`,
`Erdos1162.subgroup_count_benchmark_lower`,
`Erdos1162.subgroup_order_count_lower`,
`Erdos1162.subgroup_order_gaussian_of_counting_asymptotic`,
`Erdos1162.subgroup_order_concentration_count_lower` and
`Erdos1162.subgroup_order_concentration_of_counting_asymptotic`; and
`comparator.json` selects these seven, permitting only `propext`,
`Quot.sound` and `Classical.choice`.

The compared statements give no rate of convergence. Sarid's exponential
relative error $O(2^{-cn})$ and his saddle-point and elementary approximations
of $L_n$ are not formalized. The unconditional concentration at $3/8$ is not
one of the seven: it is the composition of the count asymptotic with the
conditional form. The theorems take $r$ as any positive sequence satisfying the
saddle equation for $n\ge2$; its existence is not among the seven. Outside the
comparison, the source's README says that `IdealLocalLimit.lean` and
`ConfigurationLocalLimit.lean` prove local limits in a configuration model,
that `LocalOrderTransfer.lean` proves a local limit for actual subgroups
assuming an exponential relative count bound, and that
`UpstreamBenchmark.lean` identifies $M_n$ with the finite rational expression
of Sarid's specification. None of these is recorded here.

## Who proved what

The repository credits the following, in its README and `formalization.yaml`.
None of the works below was opened here.

- **Erdős and Turán** posed both questions; they are entry 5.73 of *Some of
  Paul's favorite problems*, the booklet of the 1999 Budapest conference *Paul
  Erdős and his mathematics*, which Bloom cites as Va99.
- **L. Pyber**, *Asymptotic results for permutation groups* (1993), proved that
  the logarithm of the number of subgroups of $S_n$ has order $n^2$.
- **C. M. Roney-Dougal and G. Tracey**, arXiv:2503.05416, proved that its base-2
  logarithm is $(1/16+o(1))n^2$ (Theorem 1), and Theorem 6 gives a lower bound
  on the order of the Sylow 2-subgroup of a uniformly chosen subgroup with
  probability tending to one. The README says that the Lean development proves
  its own coarse bound with exponent $(1/16+\delta)n^2$; the written orbit
  notes use their quantitative bound.
- **Amir Sarid**'s unrefereed 2026 manuscript *Precise asymptotics for subgroups
  of the symmetric group: The critical model, section capacity, and global
  reduction* gives the written argument for $s_n=L_n(1+O(2^{-cn}))$ and the
  saddle-point and elementary approximations. The README states: "The counting
  asymptotic is Sarid's, and the counting proof follows his critical family,
  lower-bound construction, orbit-deletion method and boundedness induction."
  `formalization.yaml` lists the manuscript with the relationship
  `formalizes`. Sarid submitted the counting claim to erdosproblems.com on
  1 October 2026; this corpus records it on
  [[../wiki/problems/group_theory/E1162/claims/2026_10_01_sarid|its claim page]].
- **Max Marquardt**'s working notes in the repository
  [incrediblecrab/armchair-mathematics](https://github.com/incrediblecrab/armchair-mathematics),
  at the revision of 23 September 2026 that the README links, are credited with
  identifying the four critical even orbit actions and their generating
  function; recording, for both parities and under unproved typicality
  premises, candidate counts that are exactly $M_n$; predicting, by a Gaussian
  conditioning heuristic for a restricted even-degree model, the centering
  correction $r^2/24-r/8$, the leading variance $r^2/24$ and the scale
  $n^{1/4}$; and, in Conjecture 9.3(ii), predicting the concentration of
  $\log_2|H|/n$ at $3/8$.
- **Patrick White**'s working report of 11 August 2026 on the Erdős Problem a
  Day site, with AI assistance by Claude credited on the site, gives exact
  counts by order and a discrete theta order law within the family of
  $p$-subgroups whose nontrivial orbits all have size $p$;
  `formalization.yaml` adds that it does not solve the problem.
- **L. Babai** (1981), **A. Bochert** (1892) and **L. Pyber** (1993, on doubly
  transitive groups): the README and `formalization.yaml` say that the Lean
  primitive-order bounds follow Babai's tuple-counting and orbital-graph
  arguments and Pyber's splitting argument, and prove a weaker form, $n/10$, of
  Bochert's minimal-degree bound. The other works that `formalization.yaml`
  lists are cited only by the written orbit notes in `blueprint/`.
- **The Formal Conjectures entry** for Problem 1162 counts the same subgroups
  but leaves the intended formula unspecified and does not state the order
  question; the source says that it defines its statements independently and
  copies nothing from it.
- **Plasma AI**: the README says that Plasma AI proved the Gaussian order law
  for a uniformly chosen subgroup and wrote the Lean proof. Its novelty sentence
  reads: "To our knowledge, the proof of the Gaussian CDF limit with the stated
  normalization for a uniformly chosen subgroup of `S_n` is new", after a
  targeted search on 25 November 2026 of Bloom's problem entry, discussion and
  proof claims, Formal Conjectures, arXiv and the public web. This card repeats
  the sentence at its own strength; no search was made here.

## Sarid's Lean development

Sarid's repository,
[aimir/symmetric-subgroup-asymptotics](https://github.com/aimir/symmetric-subgroup-asymptotics),
carries no license on GitHub, as its repository record read on 2026-12-05
shows; nothing of it is held or quoted here. This corpus's
[[../wiki/problems/group_theory/E1162/claims/2026_10_01_sarid|claim page for Sarid's claim]]
links its manuscript and its `formal/` folder at commit
`f9fa8d09d6df428b00edfb725da4ef0fca42cc87`. The erdos-1162 repository cites
the later commit `b1f33ddf5ce490475e4e915dc7b635d1a2d2fc84`, in its README and
`formalization.yaml`.

At that commit, the README says, Sarid's Lean 4.30.0 source gives a proof term
for the exponential-error endpoint under seven named hypotheses, in
`formal/SymmetricSubgroupAsymptotics/MarkedC4PublishedSevenTargets.lean`. The
lines it links hold the declarations
`SymmetricSubgroupAsymptotics.Non2UnipotentPrefixFiniteMenu.T1_of_seven_published_inputs`
and
`SymmetricSubgroupAsymptotics.Non2UnipotentPrefixFiniteMenu.allTargets_of_seven_published_inputs`;
only their names were read here. The repository states that no upstream file
is imported or vendored, that its Lean proof follows Sarid's mathematics and,
in places, the statements and names of his Lean lemmas, and that, unlike the
upstream endpoint, its relative count limit takes no additional hypotheses and
uses Mathlib alone, so that it does not depend on the classification of finite
simple groups. Those are the repository's statements; the two developments
were not compared here.

## Method and formal evidence

The README describes the argument in three steps. The lower bound counts
exactly $M_n$ labeled configurations of orbit layouts and binary subspaces,
built from $C_2$ on two points, the regular Klein four-group and the dihedral
group of order eight on four points and the extraspecial group of order 32 on
eight points, with one fixed point or one natural $S_3$ orbit when $n$ is odd;
all but a vanishing fraction give distinct subgroups of the prescribed orders.
Sampling the four even orbit multiplicities as independent Poisson variables
conditioned on the degree gives the Gaussian fluctuation of $\log_2|H|$. The
upper bound deletes orbits and bounds the ways to restore them, removing large
transitive orbits with order bounds for primitive groups and proving a coarse
bound with exponent $(1/16+\delta)n^2$ below a common orbit cutoff, so that the
noncritical subgroups have vanishing relative count. Once the count is
asymptotic to $M_n$, the canonical family has relative density one and the
order laws transfer to a uniformly chosen subgroup.

The project pins Lean to `v4.35.0` in `lean-toolchain` and Mathlib to
`v4.35.0` in `lakefile.toml`, with the dependency revisions in
`lake-manifest.json`. Its documented build is `lake exe cache get` followed by
`lake build`. The tree holds 1,140 Lean files with 174,105 lines; by its
textual imports, `Solution.lean` reaches 1,106 of the modules, with 169,410
lines. The seven intentional holes in `Challenge.lean` are statement
placeholders, not proof evidence.

The source's own checks, as it states them, are its own and were made by its
authors. `formalization.yaml` gives the review status "self-assessed", with no
reviewers, a `sorry` count of zero and the three standard axioms. It says that
the full development builds on Lean `v4.35.0` with only the seven deliberate
`sorry` warnings of `Challenge.lean`; that Comparator, from the toolchain's
`lake comparator`, accepts all seven theorems against `Challenge.lean` in its
paranoid mode with six kernels, having exported the declarations on macOS with
its sandbox disabled; and that `scripts/StatementCheck.lean` checks the
existence of the saddle sequence, the positivity of $M_n$, the value $M_3=8$
and the axioms of the seven theorems and of selected supporting results. A
text search of the sources made here on 2026-12-05 found no `sorry` outside
`Challenge.lean`, no `axiom` declaration and no `native_decide`.

The corpus's
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/replay_receipt|build and replay receipt]]
of 2026-12-05 records its own successful pinned build, Comparator and
empty-environment kernel replay of the seven targets, each closure with the
three standard axioms and no other. A graded statement review is filed in the
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/_index|statement fidelity record]]:
the reviewer's verdict is refutation-failed, and the review and both of its
grades find that each of the seven targets says what its result page says and
that the claim is full against the problem's Statement. These records support
acceptance of the seven results, without a numerical tier. They do not review
the paper proofs and orbit notes in the source's `blueprint/`. The Palomar
registry also built this commit in its sandbox and ran Comparator against
`Challenge.lean`; the nanoda kernel and Lean's default kernel accepted the
solution with the three standard axioms permitted, and a separate con-ron check
accepted it as well (entry PALOMAR-2026-12-05-000037, version 1). The
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/registry_record|registry record]]
states what that run checked; it and the source metadata's own Comparator runs
are reported there, not counted.

**Read status.** Claims checked. The README, `formalization.yaml`,
`comparator.json`, `Challenge.lean`, `Solution.lean`,
`Erdos1162/Statement.lean`, `Erdos1162/FinalAssembly.lean` and the dependency
configuration were read on 2026-12-05, and the seven statements and four
definitions of `Challenge.lean` were read clause by clause against the result
pages; the definitions in `Erdos1162/Statement.lean` were found textually
identical to those of `Challenge.lean`. The proofs were not read line by line:
the tree holds 1,140 Lean files with 174,105 lines, and the kernel is the
check of those. The paper proofs and orbit notes in `blueprint/` are
accepted by no check here. That source inspection is separate from the
independent statement review and the mechanical verification linked above.

## Bears on

- [[../wiki/problems/group_theory/E1162/_index|Problem 1162]]: under the
  page's Formulation, the count asymptotic bears on the first question, an
  asymptotic formula for the number of subgroups of $S_n$, which it states as
  $s_n\sim M_n$ with a coefficient formula and no rate; the Gaussian order law
  bears on the second question, read as asking for a limit law for the order
  of a uniformly random subgroup, and the concentration at $3/8$ is a weaker
  law of the same kind. The source credits the count asymptotic to Sarid and
  the order law to Plasma AI.
