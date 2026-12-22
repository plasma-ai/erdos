---
name: problems/graph_coloring/E0738/claims/2026_12_16_hodor_illingworth_micek_steiner
title: Hodor, Illingworth, Micek and Steiner on induced trees
desc: |
  The finite Gyárfás–Sumner theorem at clique bound two gives the
  finite-tree assertion by coloring compactness.
authors:
- Jedrzej Hodor
- Freddie Illingworth
- Piotr Micek
- Raphael Steiner
status: accepted
claim: proved
scope: full
evidence:
- formalized
published: 2026-12-16
submitted: 2026-12-16
links:
- url: https://github.com/RaphaelSteiner21/gyarfas-sumner
  kind: formalization
- url: https://github.com/RaphaelSteiner21/gyarfas-sumner/blob/403d60e417e1c7c0c7c25b18bb2e7962ab4c2104/Solution.lean
  kind: formalization
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-12-16-000053-v1.json
  kind: record
  date: 2026-12-16
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-16-000053&version=1
  kind: record
  date: 2026-12-16
- url: https://github.com/dumbjack/erdos-738-lean/tree/c01d2030ce6c7541d08bf26ab0b5e8411e1a5fff
  kind: formalization
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000233&version=1
  kind: record
  date: 2026-12-19
created: 2026-12-20T02:39:15Z
updated: 2026-12-22T02:30:34Z
---

***

**Claim.** Hodor, Illingworth, Micek and Steiner prove that for every
finite tree $T$ and positive integer $k$, finite simple graphs of clique
number at most $k$ omitting $T$ as an induced subgraph have bounded
chromatic number. Taking $k=2$ and applying coloring compactness gives a
positive answer to [[problems/graph_coloring/E0738/_index|Problem 738]]
for finite trees.

**Submission note.** Palomar lists the four authors' finite theorem as
PALOMAR-2026-12-16-000053 v1 on 16 December 2026. The listing names no
submitting account. Its abstract reads

> We have been working on the Gyárfás–Sumner conjecture since October 2026 with
> the help of large language models (LLMs), making steady progress along the
> way. We would like to stress that while we provided high-level guidance, all
> new ideas in the proof are due to the LLMs we used.
>
> What we make available here is, for the time being, only a Lean certificate
> demonstrating the existence of a formal proof of the conjecture. We are
> committed to digesting the proof, preparing our own human-written exposition
> and making it public, as well as to giving talks on the proof in the coming
> months.
>
> — Jedrzej Hodor, Freddie Illingworth, Piotr Micek and Raphael Steiner
>
> For every finite tree T and every positive integer k there is a number c such
> that every finite simple graph of clique number at most k with no induced copy
> of T admits a proper colouring with c colours.

Palomar also lists Hong Haomiao's application as PALOMAR-2026-12-19-000233
v1 on 19 December 2026. The listing gives no submitting account. Its
abstract reads

> Lean 4.36.0 bridge proving Erdős Problem #738 (every triangle-free simple
> graph of infinite chromatic number contains every finite tree as an induced
> subgraph) by combining the finite Gyárfás–Sumner conjecture
> (`GS.gyarfas_sumner` at k = 2) from `RaphaelSteiner21/gyarfas-sumner` with a
> self-contained Tychonoff proof of the classical de Bruijn–Erdős compactness
> theorem (1951). This repository contributes only the compactness bridge and
> target statement alignment; it does not claim authorship of
> `GS.gyarfas_sumner`.

**Covers.** Every finite tree, including the one-vertex tree, in every
triangle-free graph of infinite chromatic number. Infinite trees are
excluded. The disjoint union of the iterated Mycielski graphs in the
problem's Notes has no infinite connected subgraph.

**Depends on.** The
[[../library/graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/gyarfas_sumner|finite theorem]]
gives a single finite palette for all finite induced subgraphs of a
triangle-free graph omitting $T$. The statement review proves the
compactness step with Zorn's lemma. Consider partial colorings that
agree on each finite vertex set with some proper coloring of that set
from the palette. The empty assignment qualifies. So does the union of
a nonempty chain, since on each finite set a single member gives all
the assigned colors. Take a maximal such partial coloring. If a vertex
were uncolored, prescribing each color there would make some finite
set impossible to color. But the union of these sets and the vertex
admits a coloring agreeing with the old assignments. Its restriction
to the set for the chosen color gives a contradiction. The maximal
coloring is therefore total, and testing each edge makes it proper.

**Formalization.** Hong Haomiao's separate
[[../library/graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/erdos_738|formalization of this step]]
imports the four authors' theorem and proves
[[../library/graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/de_bruijn_erdos|de Bruijn–Erdős compactness]]
by Tychonoff's theorem. Plasma AI read its statement and proof steps
without rebuilding or replaying Hong's development.

**Dating.** The source commit and Palomar's check of the finite theorem
on Lean `v4.36.0` date to 13 December 2026. The earliest public record
located is the registration of 16 December, also used for submission
since the entry gives no separate submission time. Hong's repository
was created on 18 December and registered on 19 December. The dates
the repositories became public are unknown.

**Attribution.** The four authors credit large language models with the
new ideas and GPT-6 in Codex with the Lean proofs. Hong's README credits
AI agents with the compactness formalization under his maintenance.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the four
authors' registered source offline on Lean `v4.36.0`. Comparator accepted
`GS.gyarfas_sumner` against `Challenge.lean`. The
[[../library/graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of all 16,144 constants in the proof's dependency
closure into an empty environment. The only axioms were `propext`,
`Classical.choice` and `Quot.sound`. The target type matched the challenge
and all 653 constants in the statement passed comparison.

A fresh GPT-6 reviewer found
[[../library/graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence/verify/statement_fidelity/report|the finite statement faithful]]
and proved the finite-tree consequence for infinite hosts
(**refutation-failed**). A distinct GPT-6 grader in a fresh context
[[../library/graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. The compactness deduction uses choice and lies outside
the replayed Lean theorem. The review also gives the counterexample for
infinite trees.
