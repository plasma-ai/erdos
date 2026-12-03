---
name: problems/graph_coloring/E0944/claims/2026_09_11_kruer_kohlmeyer
title: Kruer and Kohlmeyer's Lean proof for every k and r
desc: |
  Kruer and Kohlmeyer's Lean 4 proof, certified by Conjectures.io in September
  2026, shows that for every $k\ge4$ and $r\ge1$ some $k$-chromatic graph has
  every vertex critical and no critical set of at most $r$ edges. The case $k=4$
  with $r\ge2$ is new.
authors:
- Liam Kruer
- Jensen Kohlmeyer
status: accepted
claim: proved
scope: full
evidence:
- formalized
published: 2026-09-11
submitted: null
links:
- url: https://conjectures.io/results/e7afff2c-bb07-4fa8-92b6-67a530aaad70
  kind: record
  date: 2026-09-16
- url: https://conjectures.io/results/e7afff2c-bb07-4fa8-92b6-67a530aaad70/solution
  kind: formalization
  date: 2026-09-11
- url: https://conjectures.io/results/e7afff2c-bb07-4fa8-92b6-67a530aaad70/solution/download
  kind: formalization
  date: 2026-09-11
- url: https://conjectures.io/papers/erdos944.pdf
  kind: preprint
  date: 2026-09-18
created: 2026-10-07T07:57:32Z
updated: 2026-11-29T07:20:43Z
---

***

**The theorem.** For every $k\ge4$ and every $r\ge1$ there is a finite graph
with chromatic number $k$ in which deleting any one vertex lowers the
chromatic number while deleting any set of at most $r$ edges does not. This is
the question as asked, answered yes for every such $k$ and $r$. The proof's
final theorem is the statement `Erdos944.erdos_944` of
formal-conjectures (`FormalConjectures/ErdosProblems/944.lean`, at the
formal-conjectures commit Conjectures.io's task pins) with its answer
instantiated to true,

```lean
True ↔ ∀ k ≥ 4, ∀ r ≥ 1, ∃ V G, Erdos944.SimpleGraph.IsErdos944 G k r
```

and Conjectures.io's report records that the theorem proved has exactly the
task's canonical type. The formal predicate matches the wording clause by
clause: chromatic number equal to $k$, every vertex critical (deleting it
strictly lowers the chromatic number) and every set of edges whose deletion
strictly lowers the chromatic number of cardinality greater than $r$. Its one
looser clause is the object, since the existential ranges over graphs on any
type while the problem's convention is finite graphs. The looseness is only
apparent: every graph that satisfies the formal predicate is finite. Its
chromatic number is the finite number $k$, so it is not $(k-1)$-colorable,
and by the de Bruijn–Erdős theorem some finite set $F$ of its vertices induces
a subgraph that is not $(k-1)$-colorable. A vertex $v$ outside $F$ would leave
that subgraph inside $G-v$, so $G-v$ would still have chromatic number at least
$k$, against the criticality of $v$. So every vertex lies in $F$, and the formal
statement is the finite-graph question. This argument uses only the predicate's
first two clauses, chromatic number $k$ and every vertex critical; it is this
corpus's own remark, author-recorded; no source was searched for it. Every
witness in the proof is a finite graph as well. The proof also covers $r=0$,
which the wording does not ask.

**The proof.** All three cases, $k=4$, $k=5$ and $k\ge6$, pass through one
bridge lemma: a finite graph in which every vertex admits a $(k-1)$-coloring
proper on all edges avoiding that vertex, while every $(k-1)$-coloring has
more than $r$ monochromatic edges, has chromatic number $k$, every vertex
critical and every critical edge set of size greater than $r$. For $k\ge5$
the witnesses follow the circulant construction of
[[../library/graph_coloring/skottova_2025_critical_edge_sets_vertex_critical_graphs/_index|Skottova and Steiner 2025]],
which the proof file credits. For $k=4$, the case the erdosproblems.com notes
list as open even at $r=1$, the witness is a graph on $\mathbb{Z}/n$ built from
a circulant by inserting, along each of $3t+1$ unit directions, an
Andrásfai-type graph into every gap of $3t+1$ steps of that direction's cycle
(joining gap points whose positions differ by a positive amount congruent to
$1$ modulo $3$); the inserted edges depend on position modulo $3t+1$, so the
graph is not itself a circulant. The modulus $n$ is supplied by a
Chinese-remainder existence argument. The proof shows that any $3$-coloring
with at most $r$ monochromatic edges forces an integer lift of the color
differences along those directions that a rigidity inequality forbids. Its
$k=4$ witnesses also cover $r=1$, the case of Dirac's 1970 conjecture first
proved in Lean by Chan
([[problems/graph_coloring/E0944/claims/2026_09_09_chan|claim page]]) and by
Kitamura
([[problems/graph_coloring/E0944/claims/2026_09_10_kitamura|claim page]]);
what is new is $k=4$ for every $r\ge2$.

**Authorship.** The proof file's header names Liam Kruer and Jensen Kohlmeyer
as the authors of the accompanying manuscript and states that OpenAI Codex
assisted with proof development and Lean formalization. The bounty site
credits the result to the solver handle JenW1N. Conjectures.io's exposition of
the proof, dated 18 September 2026 and linked above as the preprint, names Kruer
and Kohlmeyer as its authors and says that it was prepared with Codex
assistance from the accepted Lean file and is neither formally verified nor a
journal publication; it states that the submission does not claim Erdős's
quantitative form, that suitable graphs exist at every sufficiently large
order with $r$ tending to infinity.

**Acceptance.** Formalized. This corpus's verification rebuilt the record's
solution file, unchanged, on the repository's pinned toolchain,
`leanprover/lean4:v4.34.1` with Mathlib at the revision
`lean/lake-manifest.json` pins. The kernel replayed, from an empty environment,
every declaration the target `Bounty.target` depends on, Lean core, Mathlib and
formal-conjectures included, and accepted them all. The target's axioms are
exactly `propext`, `Classical.choice` and `Quot.sound`. Its type, and every
definition its statement reaches, are identical to the formal-conjectures
statement of Conjectures.io's task, displayed under **The theorem.** above.
There `IsCritical` and `IsCriticalEdges` say what the wording says, and every
graph the statement admits is finite, by the remark under **The theorem.** The
[[../library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_5/_index|graded fresh-context review of the statement]]
of 2026-11-29, by a reviewer and a distinct grader, both Claude Opus 5.5 agents
working from fresh contexts, found the target faithful: it says what
**The theorem.** above states and quotes, and that is the problem's question
answered yes (the record's claim F4: verdict refutation-failed, graded pass).
The review found the remark under **The theorem.**, that every graph the formal
predicate admits is finite, to be right. The grade does not cover the sentences
on the proof's witnesses, on $r=0$ or on what is new. This page's title,
description and theorem section are as the review read them. Acceptance rests on
the replay and that review. The replay receipt's Statement check says that the
finite-graph reading rests on the finiteness of the proof's witnesses, which the
replay did not recheck; its wording on this point is superseded by that remark,
under which no such recheck is needed.

The bounty site Conjectures.io holds the record
`e7afff2c-bb07-4fa8-92b6-67a530aaad70`, attacked as Prove; its certification is
reported, not counted. It records the proof as Lean-verified on 11 September
2026. It records the review as approved on 15 September 2026 under
Conjectures.io's manual-review policy v3, and the record as certified on 16
September 2026. The outcome is shown as Proved and the bounty as paid.

Conjectures.io's verification report states that its Lean kernel accepted the
file with propext, Quot.sound and Classical.choice as the only axioms. It also
states that a static scan found no imports, no axiom declarations, no `sorry`,
no `native_decide` and no unsafe options. It says the second, independent kernel
was not run, so the verdict rests on one kernel implementation.

Conjectures.io's review note describes the approval as an eligibility decision
that does not guarantee originality. It says the review used the recorded Lean
verification, with no fresh build or independent-kernel replay. It records that
the approval was reached on two separately conducted reviews by Codex agents of
one model family. It compares the target with two earlier public formalizations
of the $k=4$, $r=1$ case, by Alex Chan
([[problems/graph_coloring/E0944/claims/2026_09_09_chan|claim page]]) and by
Kenta Kitamura
([[problems/graph_coloring/E0944/claims/2026_09_10_kitamura|claim page]]), and
finds them narrower. Conjectures.io's exposition says that those authors retain
credit for that case.

The record names no individual reviewer. Both reviews were by Codex agents, and
the proof file's header credits Codex with assistance in its development. No
`refereed` evidence exists.

The erdosproblems.com page (fetched 2026-09-18T16:22Z) labeled
the problem OPEN, says the $k=4$ case remains open even for $r=1$, and lists
Chan's proof claim. On that date, the formal-conjectures catalog file on its
default branch agreed with the statement erdosproblems.com prints and tagged the
theorem research open. By its commit of 21 September 2026, the
formal-conjectures catalog tags the $k=4$ case of Dirac's conjecture research
solved and keeps `erdos_944` itself tagged research open. The formal-conjectures
commit that Conjectures.io's task pins is not public; Conjectures.io builds it
from a public formal-conjectures commit and an audit patch, and the replay
reproduced it exactly.

**Verification record.** Besides the replay under **Acceptance.**, this corpus
read the proof file,
<https://conjectures.io/results/e7afff2c-bb07-4fa8-92b6-67a530aaad70/solution>
(459,268 bytes, 9,535 lines, as fetched on 2026-09-18). Its final theorem is the
one displayed above, split into the cases $k=4$, $k=5$ and $k\ge6$. The file
contains no `sorry`, `axiom`, `native_decide`, `unsafe`, `set_option`,
`implemented_by`, `extern`, `partial` or `opaque`, has four `decide +kernel`
sites on finite cases, and declares nothing that shadows the formal-conjectures
catalog's or Mathlib's names (it sits in its own namespace with no `open`,
`instance`, `notation` or `_root_`). The bridge lemma holds as stated, and for
the $k\ge5$ witnesses at small parameters the punctured colorings, recomputed in
exact arithmetic, are proper away from the puncture. Two points the reading did
not reach rest on the kernel replay alone: the $k=4$ branch, whose witness is
too large to recompute and whose reduction chain only was traced, and the
non-colorability half of the $k\ge5$ witnesses. The two upstream predicates
`IsCritical` and `IsCriticalEdges`, which the reading inferred from the proof's
definitional `change` steps, are among the definitions the replay found
identical to the task's.

**Replay record.**
[[../library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/receipt_e0944_e7afff2c|The receipt of the kernel replay]].
