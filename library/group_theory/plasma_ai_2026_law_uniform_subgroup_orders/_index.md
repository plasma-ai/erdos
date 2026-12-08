---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders
title: The law of uniform subgroup orders
desc: |
  Plasma AI's separate Lean development proving the order law of a uniformly
  random subgroup of the symmetric group and bounds on the number of distinct
  subgroup orders; accepted here on its replayed build and two graded reviews.
license: Apache-2.0
created: 2026-12-05T05:46:45Z
updated: 2026-12-07T22:30:40Z
---

# The law of uniform subgroup orders

[[group_theory/_index|..]]

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/distinct_order_count|distinct_order_count]]: The natural logarithm of the number of distinct orders of subgroups of S_n
is eventually at least ((log 2)^2/4) sqrt(n/log n) and at most
125 sqrt(n/log n); stated and proved in the separate Lean formalization.

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/_index|evidence/]]: The held Lean formalization of the Problem 1163 order laws, as its
repository's tree at the pinned commit, with statement-review inputs and
this corpus's verification records.

[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/uniform_subgroup_order_laws|uniform_subgroup_order_laws]]: For a subgroup drawn uniformly from all subgroups of S_n, the order is a
power of 2 for even n and 3 times a power of 2 for odd n with probability
tending to 1, the exponent of 2 is asymptotically normal, and the law of the
order tends in total variation to an explicit finite law; stated and proved
in the separate Lean formalization.

***

Plasma AI, *Erdős Problem 1163: the law of uniform subgroup orders*, Lean
formalization in [plasma-ai/erdos-1163](https://github.com/plasma-ai/erdos-1163).
The source version held and replayed here is commit
`2ab8c143282e1bd8b0487968a7ecc90e951d66dd` of that separate repository, the
second commit of its history, committed on 5 December 2026 at 09:34:52 UTC. That
tree is held in the
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/_index|evidence folder]].
The statement review of 2026-12-05 read the tree of the first commit,
`80c3d80830119affc30399d66dcc2e5b91eec7b9`, committed on 5 December 2026 at
04:45:13 UTC. The two trees differ in three files, `README.md`,
`blueprint/proof.md` and `formalization.yaml`, and in no Lean source: a
comparison of the two trees path by path on 2026-12-05 found every other one of
their 1,214 paths identical.

The formalization is Plasma AI's. The source's `formalization.yaml` at the held
commit, read on 2026-12-05, names members of Plasma AI's staff as its author and
maintainers. It records that GPT-6.2 Sol, in Codex, Qwen4 Max, in OpenCode, and
Claude Opus 5.5, in Claude Code, found the proofs of the order laws and of the
upper bounds on the number of distinct orders, GPT-6.2 Sol and Claude Opus 5.5
under human direction; that GPT-6.2 Sol and GPT-6.2 Astra, in Codex, contributed
to the Lean formalization, the distinct-order bounds included, under human
direction; and that Claude Opus 5.5 and Claude Fable 5.2, in Claude Code,
checked the statements against the problem and its sources, organized the
modules, contributed to the README, blueprint and metadata, and ran the
verification, under human direction. The README says that Plasma AI derived the
order laws from the vendored results, proved the distinct-order upper bounds and
wrote the Lean formalization with AI agents, and that Plasma AI has reviewed the
proof internally; the source records no independent review.

The source declares Apache-2.0 in `formalization.yaml` and includes the license
in `LICENSE`. It vendors one library, in its own directory with its license
file and a provenance README:

- `vendor/erdos-1162/`: 1,114 Lean modules of Plasma AI's formalization of
  Problem 1162,
  [plasma-ai/erdos-1162](https://github.com/plasma-ai/erdos-1162/tree/06da04c85f98077d6ae3e5393f5b7a9915169efa)
  at commit `06da04c85f98077d6ae3e5393f5b7a9915169efa`, under their upstream
  module names. They are the import closure of the `Erdos1162` modules that the
  project imports, out of the 1,137 modules of that repository's `Erdos1162/`
  directory. The directory's own `LICENSE` is the Apache License 2.0. On
  2026-12-05 the 1,114 modules and that license were compared here, file by
  file, with the same paths of that repository at that commit, and all are the
  same bytes. That formalization has its own card,
  [[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/_index|the Problem 1162 formalization]].

The held archive is a copy on those terms. The source names Amir Sarid's Lean
development in the repository
[aimir/symmetric-subgroup-asymptotics](https://github.com/aimir/symmetric-subgroup-asymptotics/tree/b1f33ddf5ce490475e4e915dc7b635d1a2d2fc84)
at commit `b1f33ddf5ce490475e4e915dc7b635d1a2d2fc84` and says that no file of it
is imported or vendored; the vendored proof follows Sarid's mathematics and, in
places, the statements and names of lemmas in his Lean formalization. GitHub
reports no license for that repository (read on 2026-12-05), so this card
quotes nothing of it. These notices were read on 2026-12-05.

## Results and scope

Draw a subgroup $H$ uniformly from all subgroups of the symmetric group $S_n$
on $n$ labelled points, so that conjugate subgroups count separately.
`Solution.lean` supplies seven theorems that `comparator.json` selects for
comparison with the statements of `Challenge.lean`, which uses Mathlib alone:

- `Erdos1163.uniform_subgroup_order`: with probability tending to $1$, $|H|$ is
  a power of $2$ when $n$ is even and $3$ times a power of $2$ when $n$ is odd;
- `Erdos1163.uniform_subgroup_prime_factors`: with probability tending to $1$,
  the set of prime factors of $|H|$ is $\{2\}$ when $n$ is even and $\{2,3\}$
  when $n$ is odd;
- `Erdos1163.uniform_subgroup_exponent_gaussian`: the exponent of $2$ in $|H|$,
  centered at $3\lfloor n/2\rfloor/4+r^2/24-r/8$ and divided by $r/\sqrt{24}$,
  where $r$ is the positive root of a saddle equation, tends in distribution
  to the standard normal law;
- `Erdos1163.uniform_subgroup_order_total_variation_model`: the law of $|H|$ is
  within $o(1)$ in total variation of an explicit finite law;
- `Erdos1163.distinct_order_count_lower`,
  `Erdos1163.distinct_order_count_upper` and
  `Erdos1163.distinct_order_count_upper_explicit`: the number $|D_n|$ of
  distinct subgroup orders satisfies
  $\tfrac{(\log2)^2}{4}\sqrt{n/\log n}\le\log|D_n|\le125\sqrt{n/\log n}$ for
  all large $n$.

The limits carry no rates. The
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/uniform_subgroup_order_laws|order laws]]
and the
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/distinct_order_count|distinct-order bounds]]
have their own pages, with every quantifier, the definitions they reach and
what lies outside the compared statements. The development also proves
conditional upper bounds for $|D_n|$ from an order-decomposition hypothesis
and from estimates for nonalternating finite simple groups; they are not among
the seven theorems.

## Who proved what

Plasma AI's part, as the README states it: the derivation of the order laws from
the vendored results, the proofs of the upper bounds on the number of distinct
orders, and the Lean formalization. The blueprint's entry in
`formalization.yaml` also says that Plasma AI derived the order laws and proved
the two upper bounds, that the distinct-order lower bound "is known", and that
its Lean proof formalizes the construction of Beals, Chang, Gasarch and Torán.
The README and `formalization.yaml` credit others as follows; nothing of these
credits was checked against the works cited, and no literature search was made
here.

- Amir Sarid's critical family and relative counting theorem, in his manuscript
  *Precise asymptotics for subgroups of the symmetric group: The critical
  model, section capacity, and global reduction*, which the source cites in the
  same repository at commit `b1f33ddf5ce490475e4e915dc7b635d1a2d2fc84`: the
  order laws rest on them, and the vendored Problem 1162 counting proof follows
  his mathematics. His claim on Problem 1162 has
  [[../wiki/problems/group_theory/E1162/claims/2026_10_01_sarid|its claim page]],
  which cites the same repository at commit
  `f9fa8d09d6df428b00edfb725da4ef0fca42cc87`.
- Plasma AI's Problem 1162 formalization, vendored: the subgroup count credited
  to Sarid, the labelled configuration model, the concentration and Gaussian
  limits for the base-two logarithm of the order, and the order estimate for
  primitive groups that the upper bounds use.
- Max Marquardt's working notes on Problem 1162, sections 9.6 and 9.7, at
  commit `5ac76da237c3309e3a6ad9422406ad7622e2148b` of
  [incrediblecrab/armchair-mathematics](https://github.com/incrediblecrab/armchair-mathematics/blob/5ac76da237c3309e3a6ad9422406ad7622e2148b/NOTES.md#L444-L473):
  under unproved typicality premises they predict that a uniform subgroup is a
  $2$-group in even degree, that the family with a three-point $S_3$ orbit
  dominates in odd degree, and the even-degree centering correction
  $r^2/24-r/8$ and scale $n^{1/4}$.
- The erdosproblems.com discussion: ebarschkis proposed the uniform-subgroup
  reading on 1 March 2026, and Przemek Chojecki listed it beside the
  divisor-set and random-generation readings on 29 April 2026. The partial
  proof claim of 4 September 2026 by the account tienxion, crediting GPT-6,
  has
  [[../wiki/problems/group_theory/E1163/claims/2026_09_04_tienxion|its claim page]];
  the source says that it leaves the uniform order law open.
- Colva M. Roney-Dougal and Gareth Tracey
  ([[group_theory/roneydougal_2025_subgroups_symmetric_groups_enumeration_asymptotic_properties/_index|their card]]):
  random subgroups under the same sampling rule, with the logarithmic
  subgroup count (Theorem 1), the bound on the probability of nilpotence for
  $n\equiv3\pmod4$ (Theorem 4), the $2$-group law for nilpotent subgroups
  (Theorem 5) and lower bounds for the Sylow $2$-subgroup and an elementary
  abelian $2$-section (Theorem 6).
- Paul Erdős and Pál Turán, *On some problems of a statistical group-theory.
  IV*, Acta Math. Acad. Sci. Hungar. 19 (1968), 413–435, Theorem I: the
  logarithm of the number of distinct element orders of $S_n$ is asymptotic to
  $(2\pi/\sqrt6)\sqrt{n/\log n}$. The source says that this gives a stronger
  lower bound for $|D_n|$ than its own, since element orders are orders of
  cyclic subgroups, and that its Lean proof does not use the theorem.
- Erdős and Turán, *On some problems of a statistical group-theory. II*
  (1967), and problems 5.73 and 5.74 of the 1999 booklet
  ([[number_theory/various_1999_some_pauls_favorite_problems/_index|its card]]):
  cited for the uniform-subgroup reading.
- Robert Beals, Richard Chang, William Gasarch and Jacobo Torán, *On finding
  the number of graph automorphisms*, Chicago J. Theoret. Comput. Sci. 1999,
  Article 1: by the source's account, their encoding of the order of every
  subgroup of $S_n$ in $O(\sqrt{n\log n})$ bits (Section 6) gives
  $\log|D_n|=O(\sqrt{n\log n})$, which its upper bounds improve by a factor
  $\log n$, and their remark that disjoint cycles of prime lengths give
  $\log|D_n|=\Omega(\sqrt{n/\log n})$ (Section 7) is the construction of the
  lower bound. The source's `formalization.yaml` gives the relationship
  "formalizes" and says that `distinct_order_count_lower` formalizes that lower
  bound with the explicit constant $(\log2)^2/4$, using the same construction
  and Chebyshev's lower bound for the number of primes.
- John D. Dixon, *The probability of generating the symmetric group* (1969):
  two independent uniform permutations generate $A_n$ or $S_n$ with probability
  tending to $1$. The README draws from it the order law of the subgroup
  generated by a fixed number $k\ge2$ of uniform permutations; no Lean file of
  the source states it.
- Liam Naughton and Götz Pfeiffer, J. Integer Seq. 16 (2013), Article 13.5.8:
  the number of distinct subgroup orders through degree $13$ (OEIS A218913).
- Attila Maróti, J. Algebra 258 (2002); Simon Guest, Joy Morris, Cheryl E.
  Praeger and Pablo Spiga, Trans. Amer. Math. Soc. 367 (2015); David Easdown
  and Cheryl E. Praeger, Bull. Austral. Math. Soc. 38 (1988): cited by the
  blueprint for the conditional reduction to finite simple groups, whose
  simple-group estimate remains a hypothesis there.
- W. A. Manning, *On the limit of the degree of primitive groups*, Trans. Amer.
  Math. Soc. 12 (1911), 375–386: the source says that Sections 1 to 8 of the
  paper show, under stated side conditions, that a generator of prime order that
  joins two orbits of a subgroup while adding as few new points as possible has
  at most one new point in each cycle, and that Section 10 applies this
  orbit-merging argument to primitive groups. The source's `formalization.yaml`
  gives the relationship "adapts" and says that the upper-bound proofs adapt the
  argument to conjugation-stable families of permutations of prime order $p>2$
  with at most $q<p$ nontrivial cycles, naming three Lean theorems of that
  adaptation, `exists_prime_bridge_card_sdiff_le`,
  `exists_terminal_support_of_prime_order` and
  `is_two_pretransitive_of_prime_order_small_motion`. The blueprint cites
  Sections 1 to 8 and 10 of the paper in its Section 7.
- Mathlib's Chebyshev bounds `Chebyshev.pi_ge'` and
  `Chebyshev.eventually_primeCounting_le`, used by the distinct-order proofs.

## Method and formal evidence

By the vendored counting asymptotic, the number of subgroups of $S_n$ is
asymptotic to the number of labelled configurations built from orbits of four
types ($C_2$ on two points, the Klein four-group and the dihedral group of
order eight on four points, an extraspecial group of order $32$ on eight
points) and, in odd degree, a fixed point or an $S_3$ orbit; all but a
vanishing share of configurations embed injectively into the subgroups,
preserving the order. The order laws follow from the explicit configuration
law. The distinct-order lower bound uses disjoint cycles of distinct prime
lengths and Chebyshev's lower estimate; the upper bounds count prime
valuations of orders in dyadic prime ranges.

The separate project pins Lean to `v4.35.0` in `lean-toolchain` and Mathlib to
`v4.35.0` in `lakefile.toml`, with dependency revisions in
`lake-manifest.json`. Its documented build is `lake exe cache get` followed by
`lake build`. The seven intentional holes in `Challenge.lean` are statement
placeholders, not proof evidence.

The source's own checks, as it states them: its review status is
self-assessed, with no reviewers listed; its metadata reports a build of the
full development with only the seven intended `sorry` warnings, the three
standard axioms for the seven theorems, and Comparator's acceptance of all
seven, the declarations exported on macOS with Comparator's sandbox disabled;
`scripts/StatementCheck.lean` restates the probabilities as ratios of
cardinalities and prints axioms. A workflow,
`.github/workflows/palomar.yaml`, runs the Palomar registry's preflight only
when started by hand, and nothing in the tree shows that it ran. These checks
are the source's own, made by its authors.

The corpus's
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/replay_receipt|build and replay receipt]]
of 2026-12-05 records its own successful pinned build, Comparator and
empty-environment kernel replay of the seven targets, each closure with the
three standard axioms and no other. A graded statement review is filed on this
card
([[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/_index|the record]]):
its verdict is refutation-failed, the seven targets say what the claim page
and the result pages say, and it found the claim partial against the problem's
Statement while the problem page adopted no reading of it. A second-cycle
review of 2026-12-07
([[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/full_scope/_index|its record]])
examined the claim as a full answer against the Statement as the problem
page's Formulation now reads it: its verdict is refutation-failed, and it
finds that the four order laws answer the question so read. These records
support acceptance of the seven results, without a numerical tier. They do not
review the paper proofs in the source's `blueprint/`. The Palomar registry
also built this commit in its sandbox and
ran Comparator against `Challenge.lean`; the nanoda kernel and Lean's default
kernel accepted the solution with the three standard axioms permitted, and a
separate con-ron check accepted it as well (entry PALOMAR-2026-12-05-000046,
version 1). The
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/registry_record|registry record]]
states what that run checked; it and the source metadata's own Comparator runs
are reported there, not counted. On 2026-12-05 a text search of the sources
found no `sorry` outside `Challenge.lean` and no `axiom`, `admit` or
`native_decide`; the vendored modules use `decide +kernel` 2,263 times. A text
search is not a build and does not show the axiom closure.

Read status: claims checked. The README, `formalization.yaml`,
`Challenge.lean`, `Solution.lean`, `comparator.json`,
`Erdos1163/Statement.lean`, the definition of `orderModelProbability` in
`Erdos1163/PalomarOrderModel.lean`, the dependency configuration, the vendored
directory's README and license, and the introduction and headings of
`blueprint/proof.md` were read on 2026-12-05 in the tree of the first commit;
the README and `formalization.yaml` of the held commit, and every line in which
its tree differs from the first, were read on the same day; and the seven
statements and six definitions of `Challenge.lean` were read clause by clause
against the result pages. The proofs were not read line by line: the development
has 12,730 lines of Lean of its own in 82 files beside 170,415 lines in the
1,114 vendored files, and the kernel is the check of those. The paper proofs in
`blueprint/` are accepted by no check here. That source inspection is separate
from the independent statement review and the mechanical verification linked
above.

## Bears on

**Readings of Problem 1163.** The problem asks to describe, by statistical
means, the arithmetic structure of the orders of subgroups of $S_n$. Its page
reads the question, by its Formulation, as asking for limit laws for the
factorization of the order of a subgroup drawn uniformly from all subgroups of
$S_n$, which is reading (1) of the three proposed in the erdosproblems.com
discussion thread: (1) the order of a subgroup chosen
uniformly at random from all subgroups of $S_n$, with its logarithm, its
$p$-adic valuations and its number of prime factors as the statistics; (2) the
set of orders of subgroups as a subset of the divisors of $n!$; and (3) the
order of the subgroup generated by a few random permutations.

- [[../wiki/problems/group_theory/E1163/_index|Problem 1163]]:
  `uniform_subgroup_order`, `uniform_subgroup_prime_factors`,
  `uniform_subgroup_exponent_gaussian` and
  `uniform_subgroup_order_total_variation_model` bear on reading (1), the
  question as the problem page reads it: they give limit laws for the order of
  a uniformly random subgroup, without rates, and the claim page records them
  as a full answer in that reading.
  `distinct_order_count_lower`, `distinct_order_count_upper` and
  `distinct_order_count_upper_explicit` bear on reading (2): they give the
  order of magnitude of $\log|D_n|$, not its constant, and nothing on which
  divisors of $n!$ lie in $D_n$. No theorem bears on reading (3), which the
  README answers from Dixon's theorem without a Lean proof.
- [[../wiki/problems/group_theory/E1162/_index|Problem 1162]]: its page reads
  the second question as asking for a limit law for the order of a uniformly
  random subgroup of $S_n$. The four order laws are statements about the law
  of that order: its parity class, its prime factors, the Gaussian law of its
  exponent of $2$, and its total-variation distance to an explicit finite law.
  Whether they answer that question is not assessed here. The subgroup count
  of the first question is in the vendored library and is not among this
  source's seven theorems.
