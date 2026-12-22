---
name: extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean
desc: |
  Juan Pablo Traverso Gianini formalizes Das and Fox's proof of the
  Murty–Simon bound and its unique equality case in Lean 4.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T03:14:38Z
---

# extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 742.

[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/murty_simon|murty_simon]]: A diameter-$2$-critical graph on $n$ vertices has at most
$\lfloor n^2/4\rfloor$ edges, with equality only for the balanced
complete bipartite graph.

***

Juan Pablo Traverso Gianini, *The Murty–Simon conjecture in Lean 4*,
[jtraverso/murty-simon-conjecture](https://github.com/jtraverso/murty-simon-conjecture/tree/adadd2fbd0ba9e9c71faadd105f357f7b12a814f),
the version registered on 1 November 2026 in
[Palomar](https://data.palomar-registry.org/entries/PALOMAR-2026-11-01-000011-v1.json).
The README credits Claude Opus 5.5 in Claude Code with writing the Lean
development under the author's direction and says the paper's authors
were not involved.

**Digest.** The Lean theorem
[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/murty_simon|murty_simon]]
formalizes the inequality in
[[extremal_graph_theory/das_fox_2026_proof_murty_simon_conjecture_diameter_2_critical_graphs/theorem_1_1|Das and Fox's Theorem 1.1]].
Four more theorems give the equality case, sharpness and Lemmas 1.2
and 1.3 on maximal matchings. The development uses extended diameter
and expresses division by four in the natural numbers.

**Held source.** The
[archive](evidence/assets/erdos_742_formalization.tar.gz) contains the
entire tree at the registered commit. The repository's `LICENSE` and the
header of `Solution.lean` give Apache 2.0, read on 2026-12-22. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proofs offline.

**Read status.** Claims checked in `Challenge.lean` and `Solution.lean`.
Parts of `MurtySimon/Main.lean` were read for structure. The
[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/evidence/verify/replay_receipt|kernel replay]]
and
[[extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 cover all five theorems.

**Bears on.** The bound answers
[[../wiki/problems/extremal_graph_theory/E0742/_index|Problem 742]]
affirmatively for every order.
