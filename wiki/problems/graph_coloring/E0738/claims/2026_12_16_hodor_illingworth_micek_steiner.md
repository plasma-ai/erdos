---
name: problems/graph_coloring/E0738/claims/2026_12_16_hodor_illingworth_micek_steiner
title: Hodor, Illingworth, Micek and Steiner on induced trees
desc: |
  The claimed finite Gyárfás–Sumner theorem at clique bound two gives the
  finite-tree assertion by compactness. Hong's Lean development formalizes
  this step.
authors:
- Jedrzej Hodor
- Freddie Illingworth
- Piotr Micek
- Raphael Steiner
status: claimed
claim: proved
scope: full
published: 2026-12-16
submitted: 2026-12-16
links:
- url: https://github.com/RaphaelSteiner21/gyarfas-sumner
  kind: formalization
- url: https://github.com/RaphaelSteiner21/gyarfas-sumner/blob/403d60e417e1c7c0c7c25b18bb2e7962ab4c2104/Solution.lean
  kind: formalization
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-16-000053&version=1
  kind: record
  date: 2026-12-16
- url: https://github.com/dumbjack/erdos-738-lean/tree/c01d2030ce6c7541d08bf26ab0b5e8411e1a5fff
  kind: formalization
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000233&version=1
  kind: record
  date: 2026-12-19
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** Hodor, Illingworth, Micek and Steiner claim that for every
finite tree $T$ and positive integer $k$, finite graphs of clique number
at most $k$ omitting $T$ as an induced subgraph have bounded chromatic
number. Taking $k=2$ and applying coloring compactness gives a positive
answer to [[problems/graph_coloring/E0738/_index|Problem 738]] for finite trees.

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

**Depends on.** The claimed
[[../library/graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/gyarfas_sumner|finite theorem]]
bounds the chromatic numbers of all finite induced subgraphs of a
triangle-free graph omitting $T$. The
[[../library/graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/de_bruijn_erdos|de Bruijn–Erdős theorem]]
then bounds the chromatic number of the whole graph. The
[[../library/graph_coloring/hong_2026_erdos_problem_738_de_bruijn_erdos_compactness_bridge/erdos_738|formalization of this step]]
imports the four authors' theorem.

**Dating.** The finite theorem and its repository date from 13 December
2026. The first public record located is the Palomar entry of 16 December.
The application is in a repository created on 18 December and registered
on 19 December. The creation dates do not establish when the repositories
became public.

**Standing.** Claimed. The four authors attribute the new ideas to large
language models. Their project file credits GPT-6 in Codex with the Lean
proofs. Hong's README attributes the compactness formalization to AI
agents under his maintenance. Neither development was built or replayed
here.
