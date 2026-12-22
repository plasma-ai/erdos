---
name: graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/evidence/verify/statement_fidelity/grade
title: "Problem 738 — grade of the finite tree coloring review"
desc: |
  Grade for Problem 738. The target covers finite trees and finite host
  graphs. The review also considers coloring compactness for infinite hosts.
created: 2026-12-22T00:57:28Z
updated: 2026-12-22T00:57:28Z
---

# Problem 738 — grade of the finite tree coloring review

***

**PASS** — The **refutation-failed** verdict in `report.md` is supported.
The formal statement matches the finite graph result. The report proves the
Claim's consequence for every finite tree in an infinite-chromatic
triangle-free graph. The printed Statement has a false broader reading if
it includes infinite trees.

## Subject and independence

The independent mathematical grader (GPT-6) examined the report on
2026-12-22 at 00:53 UTC in a fresh, isolated context, separate from both
authorship and review. The subject frozen at 00:48 UTC that day is
`GS.gyarfas_sumner` in `Challenge.lean`, registry
PALOMAR-2026-12-16-000053-v1, compared with both Statements and the Claim
in `subject.md`. The report is dated 00:51 UTC.

The permitted and actual read set was `verification.md`, `subject.md`,
`Challenge.lean` and `report.md` for each of Problems 662, 738 and 1111.
No proof, prior grade, external source or private mathematical communication
was used. The independent statement reviewer (GPT-6) records a fresh context,
no role in authorship and only the unchanged extracts and criteria for these
three problems. The comparisons are independent. The reviewer discloses
the challenge's provenance and exposition comment. I find it immaterial.
It contains no mathematical argument for the transfer and supplies neither
the induced-copy test nor the counterexample to the broader reading.

## Checks on the verdict

- **Uniform finite bound.** The finite vertex type of the tree, its
  connected acyclic graph and $k>0$ precede the choice of $c$. Both finite
  host binders follow it. Relabeling on a finite initial segment loses no
  graph. The maximum clique size exists on each finite host, with equality
  at $k$ allowed. A coloring can leave colors unused. A singleton tree
  excludes every nonempty host, so this boundary case poses no difficulty
  even if $c=0$. In general the palette can be enlarged to at least one.
- **Induced copies.** The negated existence concerns an injection preserving
  and reflecting adjacency. Restriction to its image gives exactly an
  induced copy, and an induced isomorphism followed by inclusion reverses
  the construction. As a test even at $k=2$, a four-cycle contains a path
  on four vertices as an ordinary subgraph. Its only induced subgraph of
  that order contains the closing edge. The four-cycle must therefore be
  tested for this forbidden path, as the formal hypothesis requires.
- **Infinite host.** If the host omits one fixed finite tree, so does each
  finite induced subgraph by composition. Triangle-freeness bounds each
  finite clique number by two. A common finite palette follows by taking
  $k=2$. The report's extension argument is valid with choice. In a chain
  of partial assignments a single member covers every assigned vertex of
  any given finite test set, and the empty assignment covers the empty
  chain. For a missing vertex, one obstruction per color would have finite
  union. Coloring that union together with the vertex, respecting existing
  assignments, contradicts the obstruction for its actual color. A maximal
  assignment is thus total, and two-vertex tests make it proper. A bound
  depending on the finite subgraph would break the finite-union argument.
- **Infinite trees.** In the report's construction the copies are
  independent and the new vertex sees only copies. Any remaining new
  triangle would project to an old triangle. In a coloring with the old
  number of colors, the new vertex's color is absent on copies. Replacing
  that color on old vertices by the corresponding copy colors is proper
  because the vertices changed form an independent set and each copy sees
  all its original's old neighbors. This would lower the old chromatic
  number. Iteration therefore gives finite triangle-free graphs of unbounded
  chromatic number. Their disjoint union has finite degree at every vertex
  and excludes a countably infinite star even as an ordinary subgraph.

## Limits

The report meets the focused statement-review requirements. The finite bound
is assumed only to test its consequence. The compactness deduction uses
classical set theory with choice and lies outside the declaration. The
counterexample concerns only the unrestricted interpretation. No outside
theorem, computation or dependency standing is needed beyond the stated
assumptions. This grade makes no finding on proof validity, build, replay
or acceptance tier.
