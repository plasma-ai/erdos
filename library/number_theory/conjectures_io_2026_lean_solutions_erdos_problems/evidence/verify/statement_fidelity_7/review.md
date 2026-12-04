---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_7/review
title: "Statement-fidelity review of `arc_counterexample_family` (second cycle)"
desc: |
  The reviewer's second-cycle report of 2026-11-29 comparing the theorem
  `arc_counterexample_family` of the Conjectures.io record for Problem 108 with
  the second sentence of the claim page's Claim section: verdict
  refuted-as-stated at the word "finite", with one defect of its assignment
  disclosed.
created: 2026-11-29T07:51:26Z
updated: 2026-12-04T01:58:19Z
---

# Statement-fidelity review of `arc_counterexample_family` (second cycle)

***

Claim F1: the type of `arc_counterexample_family`, read with the file's
definition `FourCycleFree`, says what the second sentence of the Claim section
of the Problem 108 claim page says.

Verdict: **refuted-as-stated**. The type does not say that the graph is
finite. As written it is strictly weaker than the sentence in that one clause.
The de Bruijn–Erdős compactness theorem closes the gap, and neither side
states that theorem. Every other clause matches, either exactly or after an
elementary reindexing that the Restatement gives.

## Subject and independence

**Reviewer.** A fresh-context reviewer commissioned only through the
assignment file
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_7/assignment.md`.
Disclosed model: Claude Opus 5.5. The reviewer took no part in writing the
claim page, the problem page, the Lean file, the formal-conjectures statement
or the first-cycle review. The reviewer has not seen the context in which any
of them was written, and has not seen the first-cycle report, grade,
assignment or extraction. The reviewer worked in isolation and contacted no
one.

**Date of examination.** 2026-11-29 (UTC).

**Frozen subject.** These paths at the freeze time 2026-11-29T06:45:23Z:

- `wiki/problems/graph_coloring/E0108/claims/2026_09_15_kohlmeyer_kruer.md`
  (the claim page). It was read only through the extraction
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_7/extraction/01_e0108_claim.txt`.
- `wiki/problems/graph_coloring/E0108/_index.md` (Problem 108). It was read
  only through the extraction
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_7/extraction/02_e0108_problem.txt`.
- the solution file of the Conjectures.io record
  `8c083793-9c3c-4960-8a23-869e54fcb584` (Problem 108),
  <https://conjectures.io/results/8c083793-9c3c-4960-8a23-869e54fcb584/solution/download>,
  which the library does not hold, lines 13, 15, 60 to 63 and 1763 to 1767
  only. These were read from the given working tree with the one `sed` command
  that the assignment prescribes.

The extraction's index,
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_7/extraction/index.txt`,
names the source path and freeze time of each extraction file. What was read
is the frozen text of those paths.

**Claim scope and convention.** The scope is F1 as section 2 of the assignment
states it. The reading is the sentence "For every $M$ there is a finite graph
$G$ with $\chi(G)>M$ such that every subgraph of $G$ containing no four-cycle
is $6$-colorable." Its context is the first sentence of the Claim section ("The
answer is no."), the page title and the page description. The problem page
supplies further context. The extraction states no convention beyond ordinary
graph-theoretic usage, and this review adds none. The Lean meaning is fixed by
Lean v4.34.1, Mathlib at `d13f23b723b8a846827a245b89c10fc7d3f11612` and
Batteries at `f2effa3d803fda822b1f97b806c47cf2adfbcbc2`.

**External revisions relied on.**

- Lean `leanprover/lean4:v4.34.1`, core source at tag `v4.34.1` of
  <https://github.com/leanprover/lean4>.
- Mathlib, <https://github.com/leanprover-community/mathlib4>, revision
  `d13f23b723b8a846827a245b89c10fc7d3f11612`.
- Batteries, <https://github.com/leanprover-community/batteries>, revision
  `f2effa3d803fda822b1f97b806c47cf2adfbcbc2`. No file was needed: the
  statement reaches no Batteries notion.
- formal-conjectures, <https://github.com/google-deepmind/formal-conjectures>,
  commit `7d1a8c9912747679d0093f6d1216420c33ee5ffa`.
- conjectures-tasks, <https://github.com/conjectures-io/conjectures-tasks>,
  commit `275ef4824c41d41f97ac4e9fff95ca471de9341d`, folder
  `pool/tier-1/erdos-108-counterexample`.

**Allowed material.** The allowed material is what section 3.3 of the
assignment lists: the assignment, the three extraction files, the task header
and footer, the eleven named lines, the formal-conjectures files of item 5,
Mathlib and Lean core source files at the pins, Batteries source files where
needed, and the three rule pages through the three prescribed `git show`
commands.

**Material actually read.**

- The assignment, and the three extraction files in full.
- The eleven named lines of the solution file.
- `docs/verification.md` in full, the section "Statement fidelity and
  validation" of `docs/lean_authoring.md`, and the section "Tiers" of
  `docs/anatomy.md`. Each was read through the prescribed `git show`
  command, saved to scratch and printed by line range.
- conjectures-tasks: `SolutionHeader.lean.txt` and `SolutionFooter.lean.txt`.
- formal-conjectures: `FormalConjectures/ErdosProblems/108.lean`,
  `FormalConjecturesForMathlib.lean` and `FormalConjecturesUtil.lean`. To check
  for a capturing name or notation, the reviewer also fetched and searched the
  37 files `FormalConjecturesForMathlib/Combinatorics/SimpleGraph/*.lean`
  imported by the root file, and
  `FormalConjecturesForMathlib/SetTheory/Cardinal/SimpleGraph.lean`. The
  search used `grep` and printed no file whole. None of these files declares
  `FourCycleFree` or a name in the namespace `Bounty`. The only notations they
  declare that touch coloring are `scoped`, and the eleven lines do not open
  them.
- Mathlib: `Mathlib/Combinatorics/SimpleGraph/Basic.lean`,
  `Mathlib/Combinatorics/SimpleGraph/Coloring.lean` (a deprecated stub that
  re-exports `Coloring/Vertex.lean`),
  `Mathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean`,
  `Mathlib/Combinatorics/SimpleGraph/Maps.lean` and
  `Mathlib/Combinatorics/SimpleGraph/Finsubgraph.lean`. A fetch of
  `Mathlib/Combinatorics/SimpleGraph/Defs.lean` returned nothing, because no
  such file exists at the revision. The reviewer fetched the repository tree
  listing once to find the split `Coloring` folder.
- Lean core: `src/Lean/ResolveName.lean` at `v4.34.1`.

**Exclusions and exposure.** The reviewer read no other corpus text, ran no
`git` command beyond the three prescribed ones, made no web search, read no
issue, pull request or discussion, and read no Conjectures.io page. The tool
harness automatically loaded the repository's root agent-instruction file into
the reviewer's context. That file holds general working rules and no text about
Problem 108, this claim page or any review of it. No excluded communication
reached the reviewer.

**Computation.** None. The review is purely by reading, so it needs no
reproduction leg and has no code to rerun.

## Restatement

This part gives the clause-by-clause reading of both sides. It is not counted
as an attack.

**The sentence.** For every $M$ (a natural number or a real number; the two
give the same statement) there exists a graph $G$ with these properties:

1. $G$ is finite.
2. $\chi(G) > M$.
3. Every subgraph $H$ of $G$ that contains no cycle of length four is properly
   colorable with at most six colors.

Here "graph" is a simple graph, and "subgraph" allows both vertex and edge
deletion. "Containing no four-cycle" means that no four distinct vertices
$v_0,v_1,v_2,v_3$ have $v_0v_1, v_1v_2, v_2v_3, v_3v_0$ all edges of $H$; the
cycle need not be induced.

**The Lean statement.** The theorem's header line, line 1765 of the solution
file (under reserved terms), is:

```lean
theorem arc_counterexample_family (M : ℕ) :
```

The next two lines, stated in words: there exist a type `V` in universe `0`
and a simple graph `G` on `V` such that `V` is nonempty, the cast of `M` into
`ℕ∞` is at most `G.chromaticNumber`, and every simple graph `J` on `V` with
`J ≤ G` and `FourCycleFree J` is `Colorable 6`.

The file's definition `FourCycleFree` (lines 60 to 63), in words: a simple
graph `H` on any vertex type is four-cycle-free when there are no vertices
`a, b, x, y` with `a ≠ b`, `x ≠ y`, and `a` adjacent to both `x` and `y`, and
`b` adjacent to both `x` and `y`. Its doc comment describes it as the absence
of a four-cycle.

The Mathlib definitions it reaches, quoted under the Apache License 2.0 from
mathlib4 at `d13f23b723b8a846827a245b89c10fc7d3f11612`:

```lean
-- Mathlib/Combinatorics/SimpleGraph/Basic.lean, lines 95-99
structure SimpleGraph (V : Type u) where
  Adj : V → V → Prop
  symm : Std.Symm Adj := by aesop_graph
  loopless : Std.Irrefl Adj := by aesop_graph
-- same file, lines 222-223
instance : LE (SimpleGraph V) where
  le x y := ∀ ⦃v w : V⦄, x.Adj v w → y.Adj v w
-- same file, line 312 (in the definition of ⊤) and line 332
  top.Adj := Ne
abbrev completeGraph (V : Type u) : SimpleGraph V := ⊤
-- Mathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean, lines 74, 163, 212
abbrev Coloring (α : Type v) := G →g completeGraph α
def Colorable (n : ℕ) : Prop := Nonempty (G.Coloring (Fin n))
noncomputable def chromaticNumber : ℕ∞ := ⨅ n ∈ Set.ofPred G.Colorable, (n : ℕ∞)
```

`G →g H` is `SimpleGraph.Hom`, a map that preserves adjacency
(`Mathlib/Combinatorics/SimpleGraph/Maps.lean`, lines 293 and 310). So
`Colorable 6` means a map to `Fin 6` that gives adjacent vertices different
colors. `chromaticNumber` is the least `n` for which `G` is `n`-colorable, and
`⊤` when no finite `n` works.

**Clause by clause.**

| Sentence | Lean type | Relation |
| -------- | --------- | -------- |
| for every $M$ | `∀ M : ℕ` | same (real $M$ reduces to natural $M$) |
| there is a graph $G$ | `∃ V : Type, ∃ G : SimpleGraph V` | same |
| $G$ finite | absent | **Lean is weaker** (Attack A2) |
| (implied) | `Nonempty V` | Lean is stronger; the sentence implies it |
| $\chi(G) > M$ | `↑M ≤ G.chromaticNumber` in `ℕ∞` | weaker at each $M$; equivalent over all $M$ |
| every subgraph | every `J ≤ G` on the same `V` | equivalent (Weakest step 2) |
| containing no four-cycle | `FourCycleFree J` | equivalent (Attack A1) |
| $6$-colorable | `J.Colorable 6` | same |

The `Nonempty V` clause: the sentence at $M$ gives $\chi(G) > M \ge 0$, and
the graph on the empty vertex set has chromatic number $0$, so $G$ is
nonempty.

The order of $\chi$: given the sentence, at each $M$ its graph satisfies
$\chi > M$, hence $\chi \ge M$. Given the Lean type, apply it at $M+1$:
$\uparrow(M+1) \le \chi$, so $\uparrow M < \chi$ in `ℕ∞`. A witness that the
bodies differ at a single $M$: at $M = 1$, the one-vertex edgeless graph has
$\chi = 1$. It satisfies the Lean body but not $\chi > 1$. The universally
quantified propositions are equivalent anyway.

## Attacks

The reviewer made five attacks. The section "Disjointness from the first cycle"
explains why each one differs from the first cycle's attacks.

**A1. Degenerate-identification analysis of the file's own definition.** The
attack enumerates every way that the four quantified vertices of
`FourCycleFree` can coincide. It asks whether some coincidence lets the
definition forbid more than four-cycles (making the hypothesis too strong) or
forbid less (making it too weak). It then tests the definition against the
competing readings of "four-cycle".

- The coincidences $a=b$ and $x=y$ are excluded by hypothesis. The coincidences
  $a=x$, $a=y$, $b=x$ and $b=y$ are each excluded by the `loopless` field,
  because `Adj a x` with $a=x$ is impossible (Mathlib `Basic.lean`, lines
  99 and 166-167). So the four vertices are pairwise distinct, and the four
  adjacencies form the cycle $a\,x\,b\,y\,a$. Conversely, a four-cycle
  $v_0v_1v_2v_3$ is matched by $a=v_0$, $x=v_1$, $b=v_2$, $y=v_3$. Symmetry of
  `Adj` makes the orientation of each adjacency irrelevant. So `FourCycleFree J`
  holds exactly when $J$ has no four-cycle subgraph.
- Degenerate graphs: on an empty vertex type, a one-vertex type, or an edgeless
  graph, the definition holds vacuously. This is correct, since such graphs have
  no four-cycle.
- Rival reading "closed walk of length four": every graph with an edge $uv$ has
  the closed walk $u\,v\,u\,v\,u$. Under that reading only edgeless subgraphs
  would count, and the sentence would be trivial. The hypotheses $a \ne b$ and
  $x \ne y$ exclude exactly these walks, so the definition takes the cycle
  reading, which is the standard one.
- Rival reading "no induced four-cycle": this class is larger, since for
  example $K_4$ has no induced $C_4$. Under it the sentence would be stronger
  than the type, and the type would not reach it without the
  triangle-freeness of the particular graphs, which the type does not state.
  The attack fails on terminology, not on the type. "Containing no four-cycle"
  means no $C_4$ subgraph in standard usage, and "induced" is always said when
  meant. The page's own context agrees: it equates these subgraphs with the
  girth-$\ge 5$ subgraphs of a triangle-free graph, which is consistent with
  the subgraph reading.

Result: the attack fails. The definition means "containing no four-cycle".

**A2. Model-class attack: find a witness of the type that is not a witness of
the sentence.** The attack treats the body of the existential as a predicate
$P(M, V, G)$ and compares the class of structures it admits with the class
the sentence's body admits. It does not compare the clauses' wording.

The search finds infinite models. At every $M$, padding any witness with
infinitely many isolated vertices gives another witness. Take $V' = V \oplus
\mathbb{N}$ and $G' = G \oplus \bot$. Then $\chi(G') = \chi(G)$, and a
four-cycle-free subgraph of $G'$ restricts to one of $G$ on $V$, which is
6-colorable, while the isolated vertices take any color. Most simply, at
$M = 0$ the pair ($V = \mathbb{N}$, $G = \bot$) satisfies $P$, and it is
infinite. Nothing in the type requires `Fintype V` or `Finite V`, and its
chromatic number lives in `ℕ∞` with value `⊤` allowed. So the type admits
infinite graphs, and the sentence says "finite".

The entailment check, which the named pattern "model-class transport instead
of entailment" makes mandatory: does the type entail the sentence anyway? It
does, but only through the de Bruijn–Erdős compactness theorem. Weakest step 3
gives the derivation. Mathlib states the theorem as
`SimpleGraph.nonempty_hom_of_forall_finite_subgraph_hom`
(`Mathlib/Combinatorics/SimpleGraph/Finsubgraph.lean`, lines 154-155, Apache
License 2.0):

```lean
theorem nonempty_hom_of_forall_finite_subgraph_hom [Finite W]
    (h : ∀ G' : G.Subgraph, G'.verts.Finite → G'.coe →g F) : Nonempty (G →g F) := by
```

Result: the attack succeeds as a difference of statement. The type is weaker
than the sentence because it omits "finite". A standard theorem that neither
side states closes the gap.

**A3. Name-resolution attack on the file's own identifier.** The attack asks
whether the token `FourCycleFree` in the theorem could elaborate to a
declaration other than the file's definition, given line 13's
`open SimpleGraph` and the header's `namespace Bounty`. The concern is a
`SimpleGraph.FourCycleFree` from Mathlib or formal-conjectures. The attack
also asks whether the other identifiers can be captured.

Lean core `src/Lean/ResolveName.lean` at `v4.34.1` (Apache License 2.0),
lines 202-203, inside `resolveGlobalName`:

```lean
      match resolveUsingNamespace env opts id ns with
      | resolvedIds@(_ :: _) => resolvedIds.eraseDups.map fun id => (id, projs)
```

The resolver tries the current namespace and its prefixes first
(`resolveUsingNamespace`, lines 146-151). It reaches the `open` declarations
(line 210) only when that search finds nothing. The definition is declared
outside every namespace of the file, which the preparer's search reports, and
so inside the header's `namespace Bounty`. The footer closes that namespace
only after the file ends. So the token resolves to `Bounty.FourCycleFree`,
whatever `SimpleGraph` declares.

`H.Adj`, `G.chromaticNumber` and `J.Colorable` use dot notation. Dot notation
resolves through the head constant `SimpleGraph` of the receiver's type, so a
declaration of the file cannot capture them. `FourCycleFree` is defined once in
the file, per the preparer's search, so no second definition can shadow it.

Result: the attack fails, with the limitation recorded under "Assignment
defects": the unread module `TaskSupport` could in principle declare a
`Bounty.Nonempty`, a `Bounty.SimpleGraph` or an instance on `SimpleGraph`.

**A4. Junk-value attack on `chromaticNumber` and the cast.** The attack looks
for a junk value that satisfies `↑M ≤ G.chromaticNumber` without the
mathematics. The infimum over an empty set in `ℕ∞` is `⊤`, which is the value
for a graph colorable by no finite number of colors. That is the correct
mathematical value (infinite chromatic number), not junk, and it can arise
only for an infinite `V`. So it is part of A2's finding, not a separate
defect. On a finite `V` the infimum is attained and equals the usual chromatic
number. The cast `ℕ → ℕ∞` is order-preserving and injective, so the
inequality means what it says. `M = 0` makes the bound vacuous, which matches
the sentence ($\chi > 0$ holds for any nonempty graph).

Result: the attack fails, apart from the infinite case already counted in A2.

**A5. Transport attack: spanning subgraphs against arbitrary subgraphs.** The
type quantifies only over graphs `J ≤ G` on the full vertex type, which are
spanning subgraphs. The sentence's "every subgraph" also allows deleting
vertices. The attack tries to find a non-spanning subgraph that escapes the
type's constraint. Weakest step 2 gives the transport proof. Result: the attack
fails.

## Checklist

**Erdos-specific audit checklist (section 4.4).**

- *Quantifiers and scope.* Pass, with one note. The order $\forall M\,\exists
  G$ is the same on both sides. At a single $M$ the bound is weaker by one
  (`≤` against $>$), and reindexing closes it over all $M$ (Restatement). The
  boundary case $M=0$ was checked. There are no almost-all, eventual or
  limit quantifiers.
- *Circularity.* Inapplicable. The review compares two statements, and no
  proof is under review.
- *Model and convention changes.* **Fails on one clause.** The type admits
  infinite graphs where the sentence requires a finite one (A2). The transfer
  is the de Bruijn–Erdős theorem, which neither side states. The other
  conventions transfer: Mathlib's `chromaticNumber` in `ℕ∞` (A4), spanning
  against arbitrary subgraphs (A5), `Colorable 6` as proper coloring with at
  most six colors, and `SimpleGraph` as a loopless undirected graph without
  multiple edges.
- *Finite and statistical overreach.* Inapplicable. Nothing is verified on
  finitely many cases or by heuristics.
- *Uniformity.* Pass. The constant $6$ is a literal on both sides and does
  not depend on $M$.
- *Extremal conclusions.* Pass. The only extremal quantity is $\chi$, checked
  in its own units, `ℕ∞` against the integers (A4 and Restatement).
- *Consequences and composition.* Inapplicable to the sentence, which has no
  "hence". The third sentence's "so" and "hence" are outside the claim.
- *Computation.* Inapplicable. No computation was used.
- *Reproduction.* Inapplicable. No rerun commands or coverage claims are in
  the subject.
- *Source and verdict fidelity.* **Fails on one clause.** The claim is itself a
  fidelity statement, and the sentence characterizes the type as giving
  finite graphs, which the type does not state (A2).

**Shared canonical failure modes (section 4.2).**

- "Almost all" upgraded to "all": inapplicable. Neither side has an
  almost-all quantifier.
- Induction that presupposes termination: inapplicable. There is no proof
  under review.
- Probabilistic or averaging heuristics as proofs: inapplicable, for the same
  reason.
- Circular use of a statement equivalent to the claim: inapplicable, for the
  same reason.
- Exceptional sets dropped from density arguments: inapplicable. There is no
  density.
- Finite verification cited as more than base-case coverage: inapplicable.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: inapplicable. The nearest analogue, an infinite structure standing
  in for a finite one, is recorded under the next item.

**Named patterns (section 4.2).**

- *Model-class transport instead of entailment:* **applies, and is the
  finding.** Judged by the models it admits, the type's body includes
  infinite graphs. Entailment of the sentence needs de Bruijn–Erdős (A2,
  Weakest step 3).
- *Uniformity over an infinite family asserted from finitely many instances:*
  pass. The type is a single universally quantified statement, and its
  constant $6$ does not depend on $M$.
- *Extremal claims audited in their own units:* pass (A4).
- *Consequence sentences are claim surfaces:* inapplicable. The claim's
  sentence has no consequence clause, and the page's "hence" sentences are
  outside the claim.
- *Carry hypotheses actually used:* pass in substance. The type drops a
  conclusion (finiteness), not a hypothesis. This is reported under A2.
- *A composition inherits its unproved premises:* inapplicable. No proof or
  composition is reviewed.
- *Reproducibility notes are claims:* inapplicable. The subject has none.
- *Verifier quotations are claims:* inapplicable. The extraction removed the
  verification text, and this check belongs to the grader.
- *Verdict words spelled in full:* complied with. The verdict is written as
  refuted-as-stated in full.
- *Certified-bracket functions fail loudly:* inapplicable. No numerics are
  involved.
- *A harness leg with no failing input is decoration:* inapplicable. There is
  no harness.
- *A gate that reads caches instead of re-running is defective:* inapplicable.
  No gate is relied on. The kernel replay is an explicit assumption.

## Weakest steps

1. **`FourCycleFree` is exactly "no four-cycle".** Rederived in A1. The step
   rests on `loopless` forcing $a \ne x$, $a \ne y$, $b \ne x$ and $b \ne y$,
   and on the two explicit inequalities. If either inequality were missing,
   the definition would forbid every edge, the hypothesis
   `FourCycleFree J` would hold only for edgeless `J`, and the type would be
   trivial. Both inequalities are present, so the step holds.

2. **Spanning subgraphs suffice.** The step is needed in the direction from
   the type to the sentence. Let $H$ be any subgraph of $G$ with vertex set
   $W \subseteq V$ and no four-cycle. Let $J$ be the graph on $V$ with the edges
   of $H$. Then $J \le G$, and $J$ has no four-cycle, since any four-cycle of
   $J$ uses only edges of $H$. The type gives a 6-coloring of $J$, and its
   restriction to $W$ is a 6-coloring of $H$. The other direction is
   immediate, because each `J ≤ G` is a subgraph of $G$. The step composes
   with step 3 unchanged.

3. **Closing the finiteness gap by de Bruijn–Erdős.** Fix $M$. The type at
   $M+1$ gives $V$ and $G$ with $\uparrow(M+1) \le \chi(G)$, so $G$ is not
   $M$-colorable. If every finite subgraph of $G$ had a homomorphism to the
   finite graph `completeGraph (Fin M)`, Mathlib's theorem would give a
   homomorphism from $G$, that is, an $M$-coloring, which is a contradiction.
   So some finite vertex set $S$ spans a subgraph of $G$ that is not
   $M$-colorable. Let $G_S$ be the induced subgraph on $S$. It is finite, and
   $\chi(G_S) > M$. Every four-cycle-free subgraph of $G_S$ is a subgraph of
   $G$, so by step 2 it is 6-colorable. So $G_S$ witnesses the sentence at
   $M$. The theorem needs the axiom of choice, which Lean's classical logic
   supplies. It is the only ingredient that the reading and the type both
   leave unstated.

## Strongest attack

The strongest attack is A2, and it succeeded.

**Defect.** The sentence asserts that each $G$ is finite. The type asserts
only `∃ (V : Type) (G : SimpleGraph V)` with `Nonempty V`, and no finiteness
hypothesis or conclusion appears anywhere in lines 1765 to 1767 or in the
definition.

**Exact witness that the type's body admits infinite graphs.** At $M=0$,
$V=\mathbb{N}$ and $G=\bot$ satisfy the body: $V$ is nonempty, $0 \le \chi$,
and the only `J ≤ ⊥` is `⊥`, which is 6-colorable. At every $M$, padding any
witness with $\mathbb{N}$ as isolated vertices preserves the body.

**Closure.** The de Bruijn–Erdős compactness theorem, in Mathlib as
`SimpleGraph.nonempty_hom_of_forall_finite_subgraph_hom`, together with the
restriction argument of Weakest step 3, recovers a finite witness at every
$M$. With it, the type and the sentence are logically equivalent. Without it,
the type says strictly less than the sentence.

The grader rules on what follows for the page.

## Premises

**Consumed corpus claims.** None. The extraction names no L-number, and the
review found no consumed corpus claim.

**External interfaces and reading depth.**

- Mathlib `Mathlib/Combinatorics/SimpleGraph/Basic.lean`: `SimpleGraph` (lines
  95-99), `SimpleGraph.irrefl` (166-167), the order `≤` (222-225), `⊤` (312),
  `completeGraph` (332). Read at definition depth.
- Mathlib `Mathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean`: `Coloring`
  (74), `Colorable` (163), `chromaticNumber` (205-212, docstring included),
  `le_chromaticNumber_iff_colorable` (214). Definitions read in full; lemma
  statements read without their proofs.
- Mathlib `Mathlib/Combinatorics/SimpleGraph/Maps.lean`: `Hom` and the notation
  `→g` (293, 310). Read at definition depth.
- Mathlib `Mathlib/Combinatorics/SimpleGraph/Finsubgraph.lean`:
  `nonempty_hom_of_forall_finite_subgraph_hom` (154-155). Statement read
  ("claims checked"); its proof was not reviewed. It serves only to name the
  closing theorem and is not a premise of the verdict.
- Lean core `src/Lean/ResolveName.lean`: `resolveUsingNamespace`
  (146-151) and `resolveGlobalName` (194-216). Read at implementation depth for
  the order of resolution.
- formal-conjectures `FormalConjectures/ErdosProblems/108.lean`: declares only
  `Erdos108.erdos_108` in `namespace Erdos108` (line 27) and the universe `u`
  (line 25), so it declares no name used by the eleven lines. The root files
  and the 38 SimpleGraph helper files were searched for capturing names and
  notation, with none found.
- conjectures-tasks header and footer, read in full. The header imports the
  formal-conjectures file of Problem 108 and a module `TaskSupport`, then opens
  `namespace Bounty`. The footer closes it.
- Batteries: not reached by the statement, and not read.

**Explicit assumptions.**

1. The record's file compiles in the corpus's replay environment, with the
   definition and the theorem as the eleven lines state them (assignment,
   section 2).
2. The kept text's words "which the kernel replayed with it" refer to that
   replay and add nothing to it (assignment, section 2).
3. The preparer's statement about the unread lines of the solution file: it
   declares no notation, macro, syntax, instance, attribute or option; line 13
   is its only `open`; `FourCycleFree` is defined once, at line 61, outside
   every section and namespace of the file; and none of its declarations is
   named `Adj`, `Colorable`, `chromaticNumber` or `Nonempty` (assignment,
   section 2).
4. Added by this review: the unread module `TaskSupport` declares nothing in
   namespace `Bounty` (in particular no `Bounty.Nonempty` or
   `Bounty.SimpleGraph`) and no notation or instance that changes `≤`,
   `Nonempty` or `SimpleGraph` as the eleven lines use them. See "Assignment
   defects".

**Batch acceptance order.** None. This is a single claim.

## Verdict and limitations

**Verdict: refuted-as-stated.** The type of `arc_counterexample_family`, read
with `FourCycleFree`, does not say what the sentence says. The sentence asserts
a finite graph for each $M$. The type asserts a graph on an arbitrary nonempty
type, with no finiteness. On that clause the type is strictly weaker. The
difference closes by the de Bruijn–Erdős compactness theorem (Mathlib's
`SimpleGraph.nonempty_hom_of_forall_finite_subgraph_hom`), which neither side
states.

Every other clause matches:

- `FourCycleFree` means exactly "containing no four-cycle".
- Spanning subgraphs are equivalent to arbitrary subgraphs.
- `Colorable 6` is $6$-colorability.
- `↑M ≤ chromaticNumber` against $\chi > M$ is equivalent over all $M$ by
  reindexing, though not at a single $M$.
- `Nonempty V` is implied by the sentence.

**Limitations.**

- The verdict rests on the three explicit assumptions of the assignment and
  on assumption 4, which was not checkable within the read set.
- The proof was not reviewed, and nothing was built. Whether the record's
  graphs are in fact finite, as the theorem's doc comment ("Arc graphs") and
  the page's other text suggest, is a fact about the proof, not the type. It
  does not change what the type says.
- Whether the theorem answers Problem 108, and the third sentence's triangle
  claim, were not assessed.
- The A1 dismissal of the induced reading of "four-cycle" is a judgment of
  standard terminology. Under the induced reading the sentence would be
  stronger still, and the type would not reach it without the triangle-freeness
  that the type does not state.

## Disjointness from the first cycle

The first cycle compared the lemma `counterexample_family` clause by clause
with the page (its attack 1). It derived from that lemma what it gives for the
problem (attack 2). It checked capture of a Mathlib name by a file
declaration, the universe, the cast of $M$, `girth` on acyclic graphs, and
`Colorable 6` against $\chi \le 6$ (attack 3).

- **A1** attacks a surface the first cycle did not read: the file's own
  definition `FourCycleFree`. Its method is to enumerate vertex coincidences
  and test rival readings of a term. That is not a clause comparison (attack
  1), not a derivation for the problem (attack 2), and not a check of a
  Mathlib name, a universe, a cast or `girth` (attack 3).
- **A2** is a model-class strategy. It searches for structures that satisfy
  the type's body and not the sentence's, and then performs the entailment
  check. Attack 1 compared the wording of clauses. A2 compares the classes of
  models admitted, and it found the finiteness gap, which a clause-by-clause
  pass over the listed clauses (object, subgraph class, chromatic bound) does
  not address.
- **A3** reverses attack 3's direction of capture. Attack 3 asked whether a
  file declaration captures a Mathlib name. A3 asks whether an opened Mathlib
  or formal-conjectures namespace captures the file's own identifier. It
  settles the question from Lean's resolver source rather than by a search of
  the file.
- **A4** attacks the junk value `⊤` of `chromaticNumber` and the empty
  infimum. Attack 3 covered the cast of $M$ and `girth`'s junk value, not this
  one.
- **A5** proves the transport between spanning and arbitrary subgraphs in the
  direction the type needs. Attack 1 compared "the class of subgraphs
  constrained" by wording. A5 is a constructive transfer, and step 3 reuses
  it.

The clause-by-clause reading appears only in the Restatement and is not
counted as an attack. On the clauses "$6$-colorable" and the universe of `V`,
no structurally different attack seemed worth making. Both are literal
matches: `Colorable 6` unfolds in one step, and the sentence carries no
universe. The first cycle's attack 3 already covers them for the sibling
lemma.

## Assignment defects

1. **The header imports an unread module.** Section 2 of the assignment says
   that the header imports the formal-conjectures file of Problem 108 and opens
   `namespace Bounty`. The header also imports a module `TaskSupport`, which
   the assignment neither mentions nor allows the reviewer to read. Because
   identifiers in the theorem resolve through the current namespace first
   (A3), a `TaskSupport` declaration in `Bounty` named `Nonempty` or
   `SimpleGraph`, or an instance or notation affecting `≤` on `SimpleGraph`,
   would change the type's meaning. The preparer's search covered only the
   solution file. This review records the gap as assumption 4. The grader should
   decide whether it needs closing.

## Exposures

None. The only material outside the read set that reached the reviewer is the
repository's root agent-instruction file, which the harness loaded
automatically. It contains no text about this subject or any review of it.
