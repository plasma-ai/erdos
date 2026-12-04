---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/statement_fidelity_5/review
title: Statement-fidelity review of four Conjectures.io targets and one lemma
desc: |
  The reviewer's report of 2026-11-29 comparing four Conjectures.io task
  targets, for Problems 579, 108, 944 and 1057, and a lemma of the Problem 108
  record with their claim pages' readings and their problems' questions:
  verdict refutation-failed for the four targets and refuted-as-stated for the
  lemma against one sentence of the Problem 108 claim page, with three defects
  of its assignment disclosed.
created: 2026-11-29T07:20:47Z
updated: 2026-12-04T01:58:19Z
---

# Statement-fidelity review of four Conjectures.io targets and one lemma

***

Problems 579, 108, 944 and 1057. Five claims, F1 to F5, as section 2 of the
assignment defines them. This is a whole-statement fidelity review under a
refutation charge. It compares statements by reading. It builds nothing and
runs no computation.

## Subject and independence

### Reviewer

The reviewer is an independent reviewer in a fresh context. It was given only
the assignment file
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_5/assignment.md`
and the operational facts needed to run the three permitted rule-page commands
and to write this report. It took no part in writing the claim pages, the
problem pages, the Lean files or the formal-conjectures statements. It had not
seen the context in which they were written. It worked in isolation and
contacted no one. Model: Claude Opus 5.5. The reviewer does not grade this
report.

### Frozen subject

The subject is the text of these eight corpus pages, frozen at
2026-11-29T06:09:03Z and cut on 2026-11-29 (UTC) to a reviewer's subject, plus
six lines of one Conjectures.io solution file:

- `wiki/problems/extremal_graph_theory/E0579/claims/2026_10_03_jordan.md` (F1)
- `wiki/problems/extremal_graph_theory/E0579/_index.md` (Problem 579)
- `wiki/problems/graph_coloring/E0108/claims/2026_09_15_kohlmeyer_kruer.md`
  (F2, F3)
- `wiki/problems/graph_coloring/E0108/_index.md` (Problem 108)
- `wiki/problems/graph_coloring/E0944/claims/2026_09_11_kruer_kohlmeyer.md` (F4)
- `wiki/problems/graph_coloring/E0944/_index.md` (Problem 944)
- `wiki/problems/integer_sequences/E1057/claims/2026_10_10_jenw1n.md` (F5)
- `wiki/problems/integer_sequences/E1057/_index.md` (Problem 1057)
- the solution file of the Conjectures.io record
  `8c083793-9c3c-4960-8a23-869e54fcb584` (Problem 108),
  <https://conjectures.io/results/8c083793-9c3c-4960-8a23-869e54fcb584/solution/download>,
  which the library does not hold, lines 13, 15 and 1797 to 1800 only (the
  lemma of F3)

The eight pages were read only through the supplied extraction in
`library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/statement_fidelity_5/extraction/`
(`index.txt` and the files `01_e0579_claim.txt` to `08_e1057_problem.txt`).
What was read is the frozen text of those paths, as the extraction's index
states. The six lines of the solution file were read once, with the one command
the assignment gives.

### Claim scope and conventions

Each claim is that a Lean statement says what its claim page's reading says,
and that this is the problem's question (the Statement, read through the
Formulation where the page has one) with the stated answer. The rows are those
of the assignment's section 2. The meaning of each Lean statement is fixed by
Lean and by formal-conjectures, Mathlib and Batteries at the revisions below.
The readings use the conventions the extraction states. Each statement is
judged as it reads in the corpus's replay environment.

### External revisions relied on

- formal-conjectures, <https://github.com/google-deepmind/formal-conjectures>,
  commit `7d1a8c9912747679d0093f6d1216420c33ee5ffa` (1 September 2026), with
  the cited commits `d5ba143cc2fafd48cc6d5b6320a3aab287c38df7` and
  `6fbb54f24ccc2e64dcfaffc28c58950e377110d2`.
- conjectures-tasks, <https://github.com/conjectures-io/conjectures-tasks>:
  `tiers/tier-1/formal-conjectures-audit-fixes.patch` at commits
  `2a58149e6edb0f1dc15b32391f8c29fdd85e9db3` (F1),
  `7af5c26410631a213de97a3d327a5fac8ad9ca14` (F2 to F4) and
  `78b724408bb5d5a0600441bcc4851273447e7d3c` (F5); the task folders
  `pool/tier-1/erdos-579-counterexample` at `2a58149e…`,
  `pool/tier-1/erdos-108-counterexample` and `pool/tier-1/erdos-944-formalized`
  at `275ef4824c41d41f97ac4e9fff95ca471de9341d`, and
  `versions/fc-v2-erdos1057-erdos-1057-89043d2c6193205901d196e4-formalized` at
  `fdf8b83a74b4edf4419462dc0ff242c21eee4a05`. The tasks name the trees
  `6a786f997e18e8f095762a2830d191b7e25e505e` (F1),
  `8432eac998110a563e03df65a28c117e97c8c142` (F2 to F4) and
  `4b69a7dca3e731dd1f28cb523b9ebd2ea32527f4` (F5).
- conjectures-validator,
  <https://github.com/conjectures-io/conjectures-validator>,
  `lean/TaskSupport.lean` at `bc4e1f7d5354fbb20d09636399ac24df2b6b63d8`.
- The replay environment: Lean `v4.34.1`, Mathlib
  <https://github.com/leanprover-community/mathlib4> at
  `d13f23b723b8a846827a245b89c10fc7d3f11612`, Batteries
  <https://github.com/leanprover-community/batteries> at
  `f2effa3d803fda822b1f97b806c47cf2adfbcbc2`, option
  `weak.google.answer = "always_true"`, and the port diffs
  `fc_6a786f99.diff`, `fc_8432eac9.diff` and `fc_4b69a7dc.diff` in
  `library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/assets/ports/`.
- The task trees' own pins, for comparison: Mathlib
  `0df444a360eaa60ab8c11dca51a86af692955474` (F1 to F4 trees) and
  `065356127b1dc0016f66b7283ce0ce2c4055aa55` (F5 tree).

### Date of examination

2026-11-29 (UTC).

### Material allowed and material read

Allowed: the material of the assignment's section 3.3.

Actually read:

- The assignment in full, and the nine extraction files in full.
- The three rule pages, each printed whole by its permitted command into
  scratch storage. Of `docs/verification.md` the reviewer read the sections
  "Independence and the assignment" and the Erdos-specific "Independence and
  exact subjects" and "Premises and source boundaries"; the other sections it
  relied on are copied in the assignment. Of `docs/lean_authoring.md` it read
  "Statement fidelity and validation" (first two paragraphs). Of
  `docs/anatomy.md` it read the start of "Tiers".
- formal-conjectures at `7d1a8c99…`: `FormalConjectures/ErdosProblems/579.lean`,
  `108.lean`, `944.lean` and `1057.lean` in full; `lean-toolchain`;
  `lakefile.toml` in full; the Mathlib and Batteries entries of
  `lake-manifest.json`; the import lists of `FormalConjecturesForMathlib.lean`
  and `FormalConjecturesUtil.lean`; `FormalConjecturesUtil/Answer.lean` in
  full; lines 18 to 90 of
  `FormalConjecturesForMathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean`;
  `FormalConjecturesForMathlib/NumberTheory/Carmichael.lean` in full.
- formal-conjectures at the cited commits: `579.lean` at `d5ba143c…`;
  `108.lean`, `1057.lean` and `Carmichael.lean` at `6fbb54f2…`, each compared
  line by line with its counterpart at `7d1a8c99…`.
- conjectures-tasks: the three patches (their file lists in full; their hunks
  for `lakefile.toml`, `lean-toolchain` and `1057.lean`; a keyword scan of every
  added and removed line for definitions, instances, notation, macros, syntax,
  attributes and options); the four `Challenge.lean` and four `manifest.json`
  files in full; `SolutionHeader.lean.txt` and `SolutionFooter.lean.txt`.
- conjectures-validator: `lean/TaskSupport.lean` in full.
- The three port diffs: their file lists, their `lakefile.toml`,
  `lean-toolchain` and manifest revision lines, and the same keyword scan.
- Mathlib: the tree listing at `d13f23b…`; and at `d13f23b…`, `0df444a…` and
  `065356…`, the definitions named in "Definitions relied on" below. They are
  in the files `Girth`, `Copy`, `Maps`, `Clique`, `Subgraph`, `DeleteEdges`,
  `Finite` and `Coloring/Vertex` under `Mathlib/Combinatorics/SimpleGraph/`,
  in `Mathlib/NumberTheory/FermatPsp.lean`,
  `Mathlib/NumberTheory/CarmichaelNumber.lean` (absent at `0df444a…`) and in
  `Mathlib/Data/Set/Card.lean`.
- Lean core at tag `v4.34.1`: `src/Init/Meta/Defs.lean` lines 515 to 528.
- Batteries: nothing. No statement under review reaches a Batteries
  definition; `Answer.lean` imports `Batteries.Lean.Expr` only for
  metaprogramming.

The links and URLs that the extraction carries were not followed.

### Exclusions and exposure

No excluded material was sought. One disclosure: when the reviewer first read a
file inside the given working tree, the tool harness placed the repository's
root agent-instruction file into the reviewer's context automatically. It
holds general repository rules (wiki roots, gates, conventions, publishing
rules). It contains no text about Problems 579, 108, 944 or 1057, the four
records, their standing or any review. Nothing in this report comes from it,
and no attack followed it. The grader rules on materiality.

The conjectures-tasks patch at `78b72440…` also carries unrelated files
(`Math15/`, `Math30/` and others). Only their names and the keyword scan
reached the reviewer.

### Computation

None. No code was written or kept, so no `util/` folder exists and there is no
rerun command. The reasoning is in this report.

### Shared derivation: what each target is

This derivation supports every claim below.

**D1. The elaborator.** In `lean/TaskSupport.lean` (conjectures-validator,
`bc4e1f7d…`), `fcTypeOfName%` looks up the named constant (lines 8 to 10) and
returns its stored type unchanged (lines 54 to 60). It substitutes no answer;
only the separate `fcValueAnswerTarget…` elaborators (lines 70 to 97) replace
an answer, and no task uses them. Each `Challenge.lean` declares
`Bounty.target` with that type, negated for F1 and F2, for example (task
folder `pool/tier-1/erdos-108-counterexample`, line 6, conjectures-tasks):

```lean
theorem target : ¬ (fcTypeOfName% "Erdos108.erdos_108") := by
```

The 579 task's line 6 has the same shape with `"Erdos579.erdos_579"`; the 944
and 1057 tasks have no negation. The manifests agree: for 944 and 1057 the
generated target hash equals the source type hash; for 108 and 579 it differs.

**D2. The answer marker.** `FormalConjecturesUtil/Answer.lean` at `7d1a8c99…`
(formal-conjectures, Apache License 2.0) registers the option with default
`alwaysTrue` (lines 66 to 69). In that mode (lines 136 to 139):

```lean
    | .alwaysTrue =>
      -- If the answer is a `sorry` of type `Prop` then default to `True` in this setting
      if expectedType? == some (Expr.sort .zero) && a == (← `(term| sorry)) then
        return .const `True []
```

The syntax test compares modulo source information (Lean `v4.34.1`,
`src/Init/Meta/Defs.lean` lines 520 to 527, `structEq`). In all four
declarations `answer(sorry)` is the left argument of `↔`, whose expected type
is `Prop`. So each stored type is `True ↔ P`, with no annotation left, and the
targets are `¬(True ↔ P)` (F1, F2) and `True ↔ P` (F4, F5). Both reduce to `¬P`
and `P`. The result is the same whether the replay sets the option or relies on
the default.

**D3. The audit patches.** Patch `2a58149e…` changes no file that
`579.lean` reaches; it deletes the library `FormalConjecturesAnswerPostpone`
from `lakefile.toml`. Patch `7af5c264…` touches neither `108.lean`,
`944.lean`, `Coloring/Vertex.lean`, `lakefile.toml`, `lean-toolchain` nor
`lake-manifest.json`. Patch `78b72440…` changes `1057.lean` in one line, line
46, from `IsCarmichael n` to `_root_.IsCarmichael n`; it moves the toolchain to
`v4.35.0-rc2` and Mathlib to `v4.35.0-rc2`, deletes the postpone library, and
changes many other files, none of which is `Carmichael.lean`,
`Data/Nat/Prime/Composite.lean`, `Answer.lean` or `1057.lean` beyond that line.

Since the first two patches leave `lean-toolchain` and `lake-manifest.json`
alone, the F1 tree and the F2 to F4 tree pin Lean `v4.33.1`, Mathlib
`0df444a…` and Batteries `4488d40d…`. The F5 tree pins Lean `v4.35.0-rc2`,
Mathlib `065356…` and Batteries `ed9b316a…` (the lines that `fc_4b69a7dc.diff`
removes from the manifest show these).

**D4. The ports.** Each port diff sets `lean-toolchain` to `v4.34.1`, sets the
Mathlib requirement to `d13f23b…` and rewrites the manifest (Mathlib
`d13f23b…`, Batteries `f2effa3d…`). `fc_8432eac9.diff` also deletes the postpone
library, which patch `7af5c264…` had left. The source files the ports change
are `HasseDeriv`, `VCDim`, `Residue`, `BusyBeavers`, `Powerset`,
`MaxPrimeFac`, `Prime/Finset`, `Sym2`, `Cardinal/Arithmetic` and the import
linter (first two ports), and `NumberField/Quadratic` and `Linter/Term`
(third). None defines anything the five statements reach. The keyword scan
found no added notation, macro, syntax, option or instance that touches graphs,
reals, naturals or Carmichael numbers; the one instance change concerns
quadratic algebras over the rationals.

**D5. Task tree against replay.** The definitions the statements reach have
the same text at Mathlib `0df444a…`, `065356…` and `d13f23b…` (only line
numbers move). One environment difference: `Nat.IsCarmichael` exists at
`065356…` and `d13f23b…` (`Mathlib/NumberTheory/CarmichaelNumber.lean` line 47)
and not at `0df444a…`. One option difference: the F2 to F4 task tree, unlike
the replay, still declares `FormalConjecturesAnswerPostpone`, which builds the
same modules with `postpone`. Which library's options Lake applies to a shared
module was not established, since Lake's source is outside the read set. This
concerns the task's own tree only, not the replay.

**D6. Cited commits against the task trees.** `579.lean` at `d5ba143c…` is
identical to `579.lean` at `7d1a8c99…`. `108.lean` and `1057.lean` at
`6fbb54f2…` differ from `7d1a8c99…` only in the module-system lines (`module`,
`public import FormalConjecturesUtil`, `@[expose] public section`); their
declarations are identical. Those lines govern visibility only.
`Carmichael.lean` is identical at both commits. In the task tree of F5,
`1057.lean` also carries the `_root_` change of D3.

### Definitions relied on

All at Mathlib `d13f23b…` unless stated (Apache License 2.0); line numbers
are at that revision.

- `SimpleGraph.egirth`, `Combinatorics/SimpleGraph/Girth.lean` 31–32: the
  infimum of lengths of cycles, `⊤` if acyclic.
- `SimpleGraph.girth`, same file 121–122: `G.egirth.toNat`, so `0` for an
  acyclic graph.
- `SimpleGraph.Colorable`, `Coloring/Vertex.lean` 163;
  `SimpleGraph.chromaticNumber`, same file 212:
  `⨅ n ∈ Set.ofPred G.Colorable, (n : ℕ∞)`.
- `SimpleGraph.Copy`, `Copy.lean` 84–87 (an injective homomorphism);
  `IsContained`, 239; `Free`, 372: `¬H ⊑ G`.
- `SimpleGraph.completeMultipartiteGraph`, `Maps.lean` 198–199:
  `.comap Sigma.fst ⊤`; `SimpleGraph.comap`, 126–128.
- `SimpleGraph.IsIndepSet`, `Clique.lean` 907–908; `IsNIndepSet`, 968–970;
  `indepNum`, 1048: `sSup {n | ∃ s, G.IsNIndepSet n s}`.
- `SimpleGraph.Subgraph.coe`, `Subgraph.lean` 136–139; `⊤ : G.Subgraph`,
  327–331; `Subgraph.induce`, 1197–1201; `Subgraph.deleteVerts`, 1311–1312.
- `SimpleGraph.deleteEdges`, `DeleteEdges.lean` 46: `G \ fromEdgeSet s`.
- `SimpleGraph.edgeFinset`, `Finite.lean` 59–60.
- `Set.ncard`, `Data/Set/Card.lean` 613: `ENat.toNat s.encard`, so `0` for an
  infinite set.
- `Nat.ProbablePrime`, `NumberTheory/FermatPsp.lean` 55–56:
  `n ∣ b ^ (n - 1) - 1`; `Nat.FermatPsp`, 67–68:
  `ProbablePrime n b ∧ ¬n.Prime ∧ 1 < n`.
- `Nat.IsCarmichael`, `NumberTheory/CarmichaelNumber.lean` 47–48:
  `2 < n ∧ ¬ n.Prime ∧ ∀ b, b.Coprime n → ProbablePrime n b`.
- formal-conjectures `7d1a8c99…`,
  `FormalConjecturesForMathlib/Combinatorics/SimpleGraph/Coloring/Vertex.lean`:
  `IsCriticalEdges`, 57–58; `Subgraph.IsCriticalVerts`, 67–68;
  `Subgraph.IsCriticalVertex`, 73; `IsCritical`, 81.
- formal-conjectures `7d1a8c99…`,
  `FormalConjecturesForMathlib/NumberTheory/Carmichael.lean` 36–37:
  `IsCarmichael`.
- formal-conjectures `7d1a8c99…`, `FormalConjecturesUtil/Answer.lean` 66–69
  and 136–149; conjectures-validator `bc4e1f7d…`, `lean/TaskSupport.lean` 8–10
  and 54–60; Lean `v4.34.1`, `src/Init/Meta/Defs.lean` 520–527.
- `Real.log`, `Filter.Tendsto`, `atTop` and `𝓝` were used at their standard
  meaning and not re-read. Only values for large `x` matter to the limit in
  F5, so the junk value `Real.log 0 = 0` cannot affect it.

## F1: the Problem 579 target

### Restatement

The target is `¬(True ↔ P)` (D1, D2), that is `¬P`, where `P` is the type
quoted below from `FormalConjectures/ErdosProblems/579.lean` lines 52 to 56 at
`7d1a8c99…` (formal-conjectures, Apache License 2.0), under
`open scoped Classical in` (line 37):

```lean
theorem erdos_579 : answer(sorry) ↔
    ∀ δ : ℝ, 0 < δ → ∃ c : ℝ, 0 < c ∧ ∀ᶠ n : ℕ in atTop,
      ∀ G : SimpleGraph (Fin n), octahedron.Free G →
        δ * (n : ℝ) ^ 2 ≤ G.edgeFinset.card →
          c * n ≤ (G.indepNum : ℝ) := by
```

with `octahedron := completeMultipartiteGraph (fun _ : Fin 3 => Fin 2)`
(lines 34 to 35). Unfolded: the vertices are pairs `(i, a)` with `i` in a
three-element set and `a` in a two-element set, adjacent exactly when their
first coordinates differ. That is $K_{2,2,2}$. `Free` forbids an injective
homomorphism, so it forbids $K_{2,2,2}$ as a subgraph, not only as an induced
one. `edgeFinset.card` is the number of edges; the classical decidability
instance cannot change a cardinality. `indepNum` is the largest size of an
independent set.

So the target says: there is a real $\delta>0$ such that for every real $c>0$
and every $N$ there are $n\ge N$ and a graph $G$ on $n$ labelled vertices with
no $K_{2,2,2}$ subgraph, at least $\delta n^2$ edges and $\alpha(G)<cn$.

The question (Statement and Formulation) asks whether for every $\delta>0$ some
$c(\delta)>0$ makes every $K_{2,2,2}$-free graph on $n$ vertices with at least
$\delta n^2$ edges have $\alpha\ge c(\delta)n$ once $n$ is large. The stated
answer is no. The target is the negation of the Formulation, clause by clause:
the same quantifier order, the same threshold dependence (the threshold may
depend on $\delta$ and $c$), the same containment notion and the same counts.

### Checklist

Erdos checklist:

- Quantifiers and scope: pass. $\forall\delta\,\exists c\,\forall^{\infty}n\,
  \forall G$ matches "for every $\delta$ there is $c(\delta)$ … once $n$ is
  large"; its negation gives infinitely many $n$, which is exactly what the
  Claim's "for every threshold $N$ there is … some $n\ge N$" says.
- Circularity: not applicable; no proof is under review.
- Model and convention changes: pass. Labelled graphs on `Fin n` cover all
  graphs on $n$ vertices; `Free` is subgraph containment; edges and
  independence number have their usual meaning.
- Finite and statistical overreach: not applicable; no finite check or
  heuristic is used.
- Uniformity: pass. $c$ may depend on $\delta$ and the threshold on both, in
  the target and the Formulation alike.
- Extremal conclusions: finding F1-c. The interval sentence for
  $\theta(K_{2,2,2})$ is an extremal statement; see Weakest steps.
- Consequences and composition: pass with findings F1-a and F1-c. "So no
  constant $c(\delta)$ exists for any $\delta\le3/2048$" follows from the
  Claim's density sentence by monotonicity in $\delta$.
- Computation: not applicable; none.
- Reproduction: not applicable; no rerun command is stated in the kept text.
- Source and verdict fidelity: pass with finding F1-b. The Formalization quote
  matches lines 52 to 56 exactly (line breaks aside), and the file at the
  quoted commit `d5ba143c…` is identical to the one at `7d1a8c99…` (D6).

Canonical failure modes:

- "almost all" upgraded to "all": not found.
- Induction presupposing termination: not applicable; no induction.
- Heuristics as proofs: not applicable.
- Circular use of an equivalent statement: not applicable.
- Exceptional sets dropped from density arguments: not found. "Density" here
  is edge density; no exceptional set is involved.
- Finite verification beyond base cases: not applicable.
- Relaxed or averaged system for the actual objects: not found; the
  Ramsey–Turán restatement is checked under Weakest steps.

Named patterns:

- Model-class transport instead of entailment: not found; the
  Formulation's equivalence of the two forms was checked by entailment both
  ways.
- Uniformity from finitely many instances: not applicable.
- Extremal claims in their own units: finding F1-c.
- Consequence sentences are claim surfaces: each "so" sentence was attacked;
  findings F1-a and F1-c.
- Carry hypotheses actually used: finding F1-c (an unstated existence of a
  limit).
- A composition inherits its unproved premises: the density and the interval
  rest on the record's file and on the 1983 theorem, both outside this review;
  recorded as limitations.
- Reproducibility notes are claims: not applicable; the kept text has none.
- Verifier quotations are claims: not applicable; the kept text quotes no
  verifier.
- Verdict words spelled in full: complied with.
- Certified-bracket functions: not applicable; no numerics.
- Harness leg with no failing input: not applicable.
- Gate reading caches: not applicable.

### Findings

- F1-a (scope). The target states only that some $\delta>0$ fails. It does not
  state the density $3/2048$, "sublinear independence number", the interval for
  $\theta$, or the answers to Balogh–Lenz and to Problem C beyond what
  $\neg P$ gives. The kept text of "The result" does not attribute those to the
  target, so this is not a misdescription. Their support lies in the record's
  file, which this review does not cover.
- F1-b (wording). "The formal target is the formal-conjectures statement
  `Erdos579.erdos_579` … with its open answer fixed to true" leaves the
  negation implicit. Read alone, that phrase describes `True ↔ P`, the opposite
  polarity. The words "(task type disprove)" and the Claim's first sentence fix
  the polarity, so no reader of the whole reading is misled. Writing "the
  negation of" would remove the slip.
- F1-c (consequence). "$\theta(K_{2,2,2})$ lies in $[3/2048,1/8]$" uses the
  Formulation's $\theta(H)=\lim_{\epsilon\to0}\lim_{n\to\infty}
  \mathrm{RT}(n,H,\epsilon n)/n^2$. The density result gives
  $\mathrm{RT}(n;K_{2,2,2};cn)\ge(3/2048)n^2$ only for infinitely many $n$, so
  it bounds the upper limit in $n$. It bounds $\theta$ only where the inner
  limit exists. The page's definition presupposes that it exists but does not
  say so. Under a lower-limit definition the lower end would not follow.
- F1-d (minor). The description's "edge density $3/2048$" means at least
  $(3/2048)n^2$ edges, normalized by $n^2$ as in the Ramsey–Turán sources. By
  $\binom n2$ it would be about $3/1024$.

### Weakest steps

1. The target's polarity. `fcTypeOfName%` returns the stored type (D1). The
   stored left side is the constant `True`, because the expected type of the
   left argument of `↔` is `Prop` and the syntax test ignores source positions
   (D2). So the target is $\neg(\mathrm{True}\leftrightarrow P)$, which is
   $\neg P$. Had the marker stayed a postponed `sorry`, the target would be
   $\neg(\mathtt{sorry}\leftrightarrow P)$ and would say nothing definite; the
   replay rules this out.
2. The Formulation's claim that its two forms are one statement. The
   Statement says: $e(G)\ge\delta n^2\Rightarrow\alpha(G)\ge cn$, that is,
   $\alpha(G)<cn\Rightarrow e(G)<\delta n^2$, that is
   $\mathrm{RT}(n;K_{2,2,2};cn)<\delta n^2$ for large $n$ with the strict
   convention $\alpha<m$. With the convention $\alpha\le m$, replace $c$ by
   $c/2$. Both directions hold, and $\theta=0$ says the same with $\epsilon$
   for $c$ wherever $\theta$ is defined.
3. The interval sentence (F1-c). The upper end follows from Theorem 1 as the
   page states it (the Statement for $\delta>1/8$). The lower end follows from
   the density result for the upper limit in $n$.

### Strongest attack

The attack sought a degenerate reading under which $\neg P$ is easier than the
negation of the Statement. Three candidates failed. If `Free` meant "no induced
copy", more graphs would be free and $\neg P$ easier; `Copy` is an injective
homomorphism, so `Free` is the usual subgraph sense. If `indepNum` had a junk
value, a junk $0$ could fake $\alpha<cn$; it is a supremum over a finite set,
so it is the true $\alpha$. If the answer marker stayed `sorry`, the target
would be meaningless; D2 shows it becomes `True`. Casts, the labelled vertex
type and the classical edge count were checked and change nothing.

### Premises

- Consumed corpus claims: none (ledger rows: none, per the assignment's
  section 2). No batch acceptance order is needed; F1 cites no other claim.
- External interfaces: the formal-conjectures, Mathlib and core definitions in
  "Definitions relied on", read at the stated lines (definitions read in full;
  no proofs). Theorem 1 of Erdős, Hajnal, Sós and Szemerédi (1983) and the
  Balogh–Lenz and LRSS problems: unread, outside this review; they bear only on
  F1-c and the Claim's literature sentences.
- Explicit assumptions, from the assignment: (A1) each record's file proves
  `Bounty.target` with the type its `Challenge.lean` gives it in the replay
  environment, and the Problem 108 file compiles there with the lemma as its
  six lines state it; (A2) the words "which the kernel replayed with it" refer
  to that replay and add nothing; (A3) the preparer searched the solution file
  and found no notation, macro, syntax, instance, attribute or option, that line
  13 is its only `open`, and that none of its declarations is named `girth`,
  `chromaticNumber`, `Colorable`, `coe`, `Subgraph` or `Nonempty`.

### Verdict and grading

**refutation-failed.** The target is $\neg P$, which is the negation of the
Statement as the Formulation reads it, and the quoted declaration is the one
the target negates in the replay environment. Limitations: findings F1-a to
F1-d; whether the record proves the result at density $3/2048$, and whether the
cited papers say what the page attributes to them, were not reviewed.

## F2: the Problem 108 target

### Restatement

The target is `¬(True ↔ P)`, that is `¬P` (D1, D2), with `P` from
`FormalConjectures/ErdosProblems/108.lean` lines 36 to 41 at `7d1a8c99…`
(formal-conjectures, Apache License 2.0), `universe u`:

```lean
theorem erdos_108 :
    answer(sorry) ↔ ∀ r ≥ 4, ∀ k ≥ (2 : ℕ), ∃ (f : ℕ),
    ∀ (V : Type u) (G : SimpleGraph V) (_ : Nonempty V)
      (hchro : f ≤ SimpleGraph.chromaticNumber G),
    ∃ (H : G.Subgraph), (SimpleGraph.girth H.coe ≥ r) ∧
    (SimpleGraph.chromaticNumber H.coe ≥ k) := by
```

`r` is a natural number: it meets only `4` and the natural-valued `girth`.
`k` and `f` are natural numbers and are cast to `ℕ∞` against
`chromaticNumber`. The target is universe-polymorphic, `Bounty.target.{u}`.

So the target says: for some $r\ge4$ and $k\ge2$ and every natural $f$ there is
a nonempty graph $G$ (on any type in universe $u$) with $\chi(G)\ge f$, possibly
$\chi(G)=\infty$, such that no subgraph $H$ has Lean-girth at least $r$ and
$\chi(H)\ge k$. Lean-girth is $0$ for a forest.

The Statement asks whether for every $r\ge4$ and $k\ge2$ some finite $f(k,r)$
makes every graph of chromatic number at least $f(k,r)$ contain a subgraph of
girth at least $r$ and chromatic number at least $k$. The stated answer is no.

Two conventions differ, and neither changes the proposition.

- Girth of a forest: Lean gives $0$, the wording $\infty$. A forest has
  $\chi\le2$, so for $k\ge3$ no forest can serve as $H$ under either convention.
  For $k=2$ both forms hold: with $f=r$, a graph of chromatic number at least
  $r$ has an $r$-critical subgraph, which has minimum degree at least $r-1$,
  so the end of a longest path closes a cycle of length at least $r$; that
  cycle alone is a subgraph of girth at least $r$ and chromatic number $2$.
- All graphs against finite graphs: if the finite form holds with some $f$,
  then $f\ge1$, and a graph (of any size) with $\chi\ge f$ is not
  $(f-1)$-colorable. By the de Bruijn–Erdős theorem a finite subgraph is not
  $(f-1)$-colorable either. The finite form gives a suitable $H$ inside it,
  and $H$ is a subgraph of $G$. The converse is immediate, since finite graphs
  exist in every universe. So the two forms are equivalent, and so are their
  negations.

Hence `¬P` is exactly the negation of the Statement, as the page's
"Formal statement" section says.

### Checklist

Erdos checklist:

- Quantifiers and scope: pass. $\forall r\ge4\,\forall k\ge2\,\exists f\,
  \forall G$ matches; `Nonempty V` excludes only the empty graph, which no
  $f\ge1$ admits.
- Circularity: not applicable; no proof is under review.
- Model and convention changes: pass. Girth junk and the all-graphs object
  were both checked (Restatement).
- Finite and statistical overreach: not applicable.
- Uniformity: pass. $f$ depends on $r$ and $k$ only, in both.
- Extremal conclusions: not applicable; no extremum is claimed.
- Consequences and composition: pass. "For $k\ge3$ the difference is
  immaterial", "at $k=2$ both forms hold" and "So the negation the target
  states is the negation of the Statement" were each re-derived. The last
  sentence of the section ("the refutation holds under both readings") rests
  on the proof's witnesses being finite, which is outside review; the
  Restatement gives a statement-level reason that does not need it.
- Computation: not applicable.
- Reproduction: not applicable.
- Source and verdict fidelity: pass. The cited file at `6fbb54f2…` differs from
  the task tree only in module-system lines (D6), which the page does not
  mention and which change nothing. The page's description of `girth` and
  `egirth` matches Mathlib at all three revisions.

Canonical failure modes:

- "almost all" upgraded to "all": not found.
- Induction presupposing termination: not applicable.
- Heuristics as proofs: not applicable.
- Circular use of an equivalent statement: not applicable.
- Exceptional sets dropped from density arguments: not applicable; no density.
- Finite verification beyond base cases: not applicable.
- Relaxed or averaged system: not found; the all-graphs object is transferred
  to finite graphs by a proved compactness step.

Named patterns:

- Model-class transport instead of entailment: not found; the finite and
  all-graphs forms were related by entailment both ways.
- Uniformity from finitely many instances: not applicable.
- Extremal claims in their own units: not applicable.
- Consequence sentences are claim surfaces: each "so" and "hence" of the
  "Formal statement" section was attacked; all survive.
- Carry hypotheses actually used: pass; the de Bruijn–Erdős step needs the
  axiom of choice, which Lean's `Classical.choice` supplies.
- A composition inherits its unproved premises: not applicable at statement
  level.
- Reproducibility notes are claims: not applicable.
- Verifier quotations are claims: not applicable; the kept text quotes no
  verifier ruling.
- Verdict words spelled in full: complied with.
- Certified-bracket functions: not applicable.
- Harness leg with no failing input: not applicable.
- Gate reading caches: not applicable.

### Findings

- F2-a. The target says only "the answer is no". The description's and the
  Claim's family (girth five, six colors, $r=5$, $k=7$) are not stated by the
  target; they belong to the lemma, reviewed as F3.
- F2-b. The page justifies the finite against all-graphs issue by the proof's
  witnesses. A justification at the level of the statement exists (de
  Bruijn–Erdős, Restatement), so the target's meaning does not depend on the
  proof.
- F2-c. The page cites Mathlib's `girth` "at the revision
  `lean/lake-manifest.json` pins". That corpus file is outside the read set.
  The definition has the same text at all three Mathlib revisions, so the
  citation's revision does not matter.

### Weakest steps

1. The type of `r`. It is never annotated. It meets the literal `4` and
   `SimpleGraph.girth H.coe ≥ r`, whose left side is natural-valued; no cast
   into an unknown type is possible, so unification makes `r` natural.
2. The $k=2$ case under the girth-$0$ convention (Restatement).
3. Finite against all graphs, including graphs with $\chi=\infty$, which meet
   every hypothesis `f ≤ χ(G)` (Restatement, by de Bruijn–Erdős).

### Strongest attack

The attack tried to make `¬P` true for a reason the Statement does not share.
Route one: an infinite graph with $\chi=\infty$ satisfies every hypothesis
$f\le\chi(G)$ at once. If such a graph had no subgraph of girth at least $r$
with $\chi\ge k$, `¬P` would hold through infinite graphs alone. But then each
of its finite subgraphs with $\chi\ge f$ (which exist by de Bruijn–Erdős)
would refute the finite form too, so no gap opens. Route two: girth junk at
$k=2$ makes Lean demand a cycle; graphs with $\chi\ge r$ have long cycles, so
$P$ does not fail at $k=2$. Route three: a postponed answer marker; D2 rules it
out. All three failed.

### Premises

- Consumed corpus claims: none. The links to Rödl's and the Nguyen–Walczak
  claim pages in the Claim section concern other cases and are not consumed by
  this fidelity claim. No batch order is needed; F2 does not rely on F3.
- External interfaces: the definitions in "Definitions relied on" (read in
  full); the de Bruijn–Erdős theorem and the critical-subgraph and longest-path
  facts, standard results applied in their usual form and not read from a
  source (the last two re-derived above).
- Explicit assumptions A1, A2 and A3, as stated under F1.

### Verdict and grading

**refutation-failed.** The target is the negation of the Statement, with no
junk value or convention doing the work. Limitations: F2-a to F2-c; the proof,
the record page and the corpus's own Lean manifest were not reviewed.

## F3: the lemma `counterexample_family`

### Restatement

The solution file is compiled between `SolutionHeader.lean.txt` (imports
`FormalConjectures.ErdosProblems.«108»` and `TaskSupport`, then
`namespace Bounty`) and `SolutionFooter.lean.txt` (`end Bounty`). Its line 13
opens the namespace `SimpleGraph`, and its line 15 declares the universe `u`.
Line 1797 is a docstring. The header line, line 1798 (under reserved terms;
quoted as the assignment permits), is:

```lean
theorem counterexample_family (M : ℕ) :
```

Lines 1799 and 1800, in words: there exist a type `V` in universe `u` and a
simple graph `G` on `V` such that `V` is nonempty, `M` (cast to `ℕ∞`) is at
most `G.chromaticNumber`, and every `H : G.Subgraph` with `5 ≤ H.coe.girth`
satisfies `H.coe.Colorable 6`.

Names resolve to Mathlib: each is reached by dot notation on a
`SimpleGraph` or a `G.Subgraph`, and by assumption A3 the file declares none of
these names and no notation or instance.

So the lemma says: for every natural $M$ there is a nonempty graph $G$ on some
type, with $\chi(G)\ge M$, all of whose subgraphs of Lean-girth at least $5$
are $6$-colorable. A subgraph of Lean-girth at least $5$ has a cycle and no
cycle of length $3$ or $4$.

The reading of F3 is the Acceptance sentence and the Claim section's first two
sentences:

- Acceptance: "for every $M$ it gives a graph of chromatic number at least $M$
  all of whose subgraphs of girth at least $5$ are $6$-colorable."
- Claim, sentence 1: "The answer is no."
- Claim, sentence 2: "For every $M$ there is a finite graph $G$ with
  $\chi(G)>M$ such that every subgraph of $G$ containing no four-cycle is
  $6$-colorable."

The second part of the claim is that a proof of the lemma answers the
Statement no at $r=5$, $k=7$.

### Comparison

- Acceptance sentence: matches. Forests, which Lean-girth excludes, are
  $2$-colorable, so including them changes nothing.
- Answer no at $r=5$, $k=7$: follows. Given $f$, take $M=f$. The lemma's
  graph is nonempty with $\chi\ge f$, and any subgraph of Lean-girth at least
  $5$ is $6$-colorable, so its chromatic number is at most $6<7$. So $P$ of F2
  fails at $r=5$, $k=7$, in the same universe. Since girth at least $r\ge5$
  implies girth at least $5$, the same graphs refute every $r\ge5$ with
  $k\ge7$, as the Claim's third sentence says.
- Claim sentence 2: **differs** in two places.
  - "finite graph": the lemma's `V` is any type; the type does not say that
    $G$ is finite. This is bridgeable at statement level: by de Bruijn–Erdős
    some finite subgraph $F$ has $\chi(F)\ge M$, and every subgraph of $F$ is a
    subgraph of $G$.
  - "every subgraph … containing no four-cycle is $6$-colorable": the lemma
    constrains only subgraphs of girth at least $5$, which have no triangle.
    A four-cycle-free subgraph that contains a triangle is outside the lemma's
    hypothesis, and nothing in the type bounds its chromatic number. The page
    bridges the gap with its third sentence, "The graphs are triangle-free".
    That is a property of the constructed graphs. The lemma's type does not
    state it, and it rests on the proof, which is outside this review. From
    the type alone, sentence 2 follows for some family only through Rödl's
    theorem (the case $r=4$: large chromatic number forces a triangle-free
    subgraph of large chromatic number) together with compactness: pass to a
    triangle-free subgraph of chromatic number above $M$, in which
    four-cycle-free subgraphs are forests or have girth at least $5$. That
    route adds a deep external theorem; the lemma's type does not say it.
  - "$\chi(G)>M$" against "$M\le\chi(G)$": immaterial, since $M$ is
    arbitrary.

### Checklist

Erdos checklist:

- Quantifiers and scope: fail. The universal over subgraphs in sentence 2
  ranges over four-cycle-free subgraphs; in the lemma it ranges over the
  smaller class of girth-at-least-$5$ subgraphs.
- Circularity: not applicable.
- Model and convention changes: fail on the object. The lemma's graph is on
  any type; sentence 2 says finite. Bridgeable by compactness, but not stated.
- Finite and statistical overreach: not applicable.
- Uniformity: pass. The colour bound $6$ and the girth bound $5$ are constants
  independent of $M$ on both sides.
- Extremal conclusions: not applicable.
- Consequences and composition: the derivation "answers no at $r=5$, $k=7$"
  passes. The bridge "the graphs are triangle-free, so their subgraphs of
  girth at least $5$ are exactly their four-cycle-free subgraphs" consumes a
  property that the lemma's type does not supply.
- Computation: not applicable.
- Reproduction: not applicable.
- Source and verdict fidelity: pass for the Acceptance sentence, which
  describes the lemma's type exactly; fail for Claim sentence 2 read as the
  lemma's content.

Canonical failure modes:

- "almost all" upgraded to "all": not found.
- Induction presupposing termination: not applicable.
- Heuristics as proofs: not applicable.
- Circular use of an equivalent statement: not applicable.
- Exceptional sets dropped from density arguments: not applicable.
- Finite verification beyond base cases: not applicable.
- Relaxed or averaged system: not applicable.

Named patterns:

- Model-class transport instead of entailment: found in a mild form. The
  wording moves from "girth at least $5$" to "containing no four-cycle", which
  look alike but are not equivalent for graphs with triangles; entailment holds
  only one way.
- Uniformity from finitely many instances: not applicable.
- Extremal claims in their own units: not applicable.
- Consequence sentences are claim surfaces: the "so" of sentence 3 was
  attacked; it rests on triangle-freeness, which the type does not give.
- Carry hypotheses actually used: found. Triangle-freeness is used and not
  carried by the lemma's statement.
- A composition inherits its unproved premises: found. Sentence 2 needs
  triangle-freeness (or Rödl's theorem), which the lemma does not supply.
- Reproducibility notes are claims: not applicable.
- Verifier quotations are claims: not applicable.
- Verdict words spelled in full: complied with.
- Certified-bracket functions: not applicable.
- Harness leg with no failing input: not applicable.
- Gate reading caches: not applicable.

### Weakest steps

1. The derivation of "no at $r=5$, $k=7$" (Comparison). It uses only
   `Colorable 6` implies $\chi\le6$, and the same universe `u` for lemma and
   target.
2. The class of constrained subgraphs: girth at least $5$ against no
   four-cycle. They agree on triangle-free graphs only.
3. Finiteness, by de Bruijn–Erdős (Comparison).

### Strongest attack

The successful attack compares the subgraph classes. Defect: the lemma's type
says "every subgraph $H$ of girth at least $5$ is $6$-colorable"; Claim
sentence 2 says "every subgraph containing no four-cycle is $6$-colorable". The
second is stronger whenever $G$ has triangles. The witness is the clause
itself: a four-cycle-free subgraph with a triangle is constrained by the
sentence and not by the lemma. The page closes the gap only by asserting that
the graphs are triangle-free, which the lemma's type does not say. The
reviewer did not exhibit one graph satisfying the lemma's property and failing
sentence 2's; the defect is that the type does not state sentence 2, not that
sentence 2 is false.

Attacks that failed: name capture (A3 and dot notation), the universe, the
`ℕ∞` cast of `M`, the girth-$0$ junk (forests are $2$-colorable), and
`Colorable 6` against $\chi\le6$ (equivalent by the definition of
`chromaticNumber`).

### Premises

- Consumed corpus claims: none. No batch order is needed.
- External interfaces: the definitions in "Definitions relied on" (read in
  full); `SolutionHeader.lean.txt` and `SolutionFooter.lean.txt` (read in
  full); the de Bruijn–Erdős theorem and Rödl's theorem, standard results not
  read from a source, used only to say how far the gap can be bridged.
- Explicit assumptions A1, A2 and A3, as stated under F1. A1 is what makes the
  six lines the whole statement of the lemma as compiled.

### Verdict and grading

**refuted-as-stated.** The difference lies between the lemma's type and the
Claim section's second sentence. The lemma says that every subgraph of girth
at least $5$ of some graph on some type is $6$-colorable. The sentence says
that every four-cycle-free subgraph of some finite graph is $6$-colorable. The
lemma's type does say what the Acceptance sentence says, and a proof of it does
answer the Statement no at $r=5$, $k=7$ (and at every $r\ge5$, $k\ge7$). Those
parts survive. Limitations: whether the record's graphs are in fact finite and
triangle-free is a question about the proof, which was not reviewed.

## F4: the Problem 944 target

### Restatement

The target is `True ↔ P`, that is `P` (D1, D2), with `P` from
`FormalConjectures/ErdosProblems/944.lean` lines 36 to 37 and 44 to 45 at
`7d1a8c99…` (formal-conjectures, Apache License 2.0), `universe u`,
`variable {V : Type u}`:

```lean
def SimpleGraph.IsErdos944 (G : SimpleGraph V) (k r : ℕ) : Prop :=  G.IsCritical k ∧
    (∀ (edges : Set (Sym2 V)), G.IsCriticalEdges edges → r < edges.ncard)
```

```lean
theorem erdos_944 :
    answer(sorry) ↔ ∀ k ≥ 4, ∀ r ≥ 1, ∃ (V : Type u) (G : SimpleGraph V), G.IsErdos944 k r := by
```

The definition is declared inside `namespace Erdos944`, so its full name is
`Erdos944.SimpleGraph.IsErdos944`. Unfolded with `Coloring/Vertex.lean`
(lines 57, 67, 73, 81): $\chi(G)=k$; for every vertex $v$, the induced graph on
$V\setminus\{v\}$ has chromatic number below $\chi$ of the top subgraph's graph,
which is isomorphic to $G$; and every set $S$ of unordered pairs with
$\chi(G\setminus S)<\chi(G)$ has `ncard` greater than $r$.

So the target says: for every natural $k\ge4$ and $r\ge1$ there is a graph on
some type with chromatic number $k$, every vertex critical, and every critical
set of pairs of `ncard` greater than $r$.

The Statement asks, for $k\ge4$ and $r\ge1$, whether there must be a graph with
chromatic number $k$, every vertex critical, and every critical set of edges of
size greater than $r$. The stated answer is yes.

Two details were checked.

- The set `edges` may contain non-edges and diagonal pairs. Deleting them does
  nothing, so $S$ is critical exactly when $S\cap E(G)$ is, and on a finite
  graph $|S|\ge|S\cap E(G)|$. So the clause says exactly that every critical
  set of actual edges has more than $r$ elements.
- Every graph satisfying the predicate is finite. The page's argument holds:
  $\chi(G)=k$ means $G$ is not $(k-1)$-colorable; by de Bruijn–Erdős a finite
  vertex set $F$ induces a non-$(k-1)$-colorable graph; a vertex $v$ outside
  $F$ would leave $\chi(G-v)\ge k=\chi(G)$, against its criticality. A second,
  independent route uses the junk value of `ncard`: if $G$ had infinitely
  many edges, deleting all of them leaves $\chi\le1<k$, a critical set of
  `ncard` $0$, so $r<0$ would be required; with finitely many edges, an
  isolated vertex is not critical (deleting it keeps $\chi=k$), so every vertex
  lies on one of finitely many edges.

So `P` is the finite-graph question as asked, and `True ↔ P` asserts its
affirmative answer. The page's Lean quotation
`True ↔ ∀ k ≥ 4, ∀ r ≥ 1, ∃ V G, Erdos944.SimpleGraph.IsErdos944 G k r` is this
type with binder types elided.

### Checklist

Erdos checklist:

- Quantifiers and scope: pass. $\forall k\ge4\,\forall r\ge1\,\exists G$
  matches "Let $k\ge4$ and $r\ge1$. Must there exist …".
- Circularity: not applicable.
- Model and convention changes: pass. The any-type object reduces to finite
  graphs (two routes above); `edges` with non-edges is harmless.
- Finite and statistical overreach: not applicable.
- Uniformity: not applicable; the witness may depend on $k$ and $r$ in both.
- Extremal conclusions: not applicable.
- Consequences and composition: pass. The finiteness argument, the kept
  text's one consequence argument, was re-derived; it uses only the first two
  clauses, as the page says.
- Computation: not applicable.
- Reproduction: not applicable.
- Source and verdict fidelity: pass. The quotation is the target's type in the
  replay environment; `944.lean` is untouched by patch `7af5c264…` and by the
  port.

Canonical failure modes:

- "almost all" upgraded to "all": not found.
- Induction presupposing termination: not applicable.
- Heuristics as proofs: not applicable.
- Circular use of an equivalent statement: not applicable.
- Exceptional sets dropped from density arguments: not applicable.
- Finite verification beyond base cases: not applicable.
- Relaxed or averaged system: not found; the any-type object is transferred to
  finite graphs by proof.

Named patterns:

- Model-class transport instead of entailment: not found; finiteness is
  entailed by the predicate.
- Uniformity from finitely many instances: not applicable.
- Extremal claims in their own units: not applicable.
- Consequence sentences are claim surfaces: "The looseness is only apparent"
  and "So every vertex lies in $F$" were attacked and survive.
- Carry hypotheses actually used: pass; the argument states that it uses only
  the first two clauses, and it does.
- A composition inherits its unproved premises: not applicable at statement
  level.
- Reproducibility notes are claims: not applicable.
- Verifier quotations are claims: not applicable.
- Verdict words spelled in full: complied with.
- Certified-bracket functions: not applicable.
- Harness leg with no failing input: not applicable.
- Gate reading caches: not applicable.

### Findings

- F4-a. The sentences "Every witness in the proof is a finite graph", "The
  proof also covers $r=0$" and the description's "The case $k=4$ with $r\ge2$
  is new" are about the proof or the literature. They are outside this review
  and were not checked. The target itself says $r\ge1$.

### Weakest steps

1. The `ncard` junk value on infinite sets. It could have made the predicate
   unsatisfiable for infinite graphs and so changed the question; both
   finiteness routes show it cannot bite on any graph the predicate admits.
2. Non-edges and diagonal pairs in `edges` (Restatement).
3. The page's de Bruijn–Erdős argument (Restatement).

### Strongest attack

The attack looked for a graph that satisfies the formal predicate but not the
wording, through the any-type object. An infinite $k$-chromatic graph with
every vertex critical would be a looser witness. Both finiteness arguments
exclude it. The attack then looked for a gap in the other direction, a finite
graph meeting the wording but failing the predicate through `ncard` or padded
sets; on a finite type every set is finite, and padding only enlarges a set.
Both directions failed.

### Premises

- Consumed corpus claims: none. No batch order is needed.
- External interfaces: the definitions in "Definitions relied on" (read in
  full); the de Bruijn–Erdős theorem, standard and not read from a source.
- Explicit assumptions A1, A2 and A3, as stated under F1.

### Verdict and grading

**refutation-failed.** The target is the problem's question for finite graphs
with the affirmative answer, and the page's quotation and finiteness argument
are right. Limitations: F4-a.

## F5: the Problem 1057 target

### Restatement

The target is `True ↔ P`, that is `P` (D1, D2). In the replay tree,
`1057.lean` reads as at `7d1a8c99…` lines 45 to 46 and 54 to 55, with line 46
changed by the patch (D3). As patched (formal-conjectures, Apache License 2.0;
under `open Nat Real Filter Set` and `open scoped Topology Asymptotics`):

```lean
noncomputable def carmichaelCounting (x : ℝ) : ℝ :=
  ({n : ℕ | _root_.IsCarmichael n ∧ (n : ℝ) ≤ x}.ncard : ℝ)
```

```lean
theorem erdos_1057 :
    answer(sorry) ↔ Tendsto (fun x ↦ Real.log (carmichaelCounting x) / Real.log x) atTop (𝓝 1) := by
```

and, from `FormalConjecturesForMathlib/NumberTheory/Carmichael.lean` lines 36
to 37 (identical at `7d1a8c99…` and `6fbb54f2…`):

```lean
def IsCarmichael (n : ℕ) : Prop :=
  ∀ b ≥ 1, n.Coprime b → n.FermatPsp b
```

Unfolded with `Nat.FermatPsp`: for every $b\ge1$ coprime to $n$, $n$ divides
$b^{n-1}-1$, $n$ is not prime, and $n>1$. Taking $b=1$, which is coprime to
every $n$, forces $n>1$ composite. Since $b\ge1$, the natural subtraction
does not truncate. So the predicate is the usual definition of a Carmichael
number. It is also equivalent to Mathlib's `Nat.IsCarmichael`: the latter's
$2<n$ follows from $n>1$ composite, and its base $b=0$ is coprime only to
$n=1$. So the `_root_` qualification fixes which name is meant without
changing the set.

The set counted is finite (bounded), so `ncard` is its size, $C(x)$. So the
target says: $\log C(x)/\log x\to1$ as the real $x\to\infty$.

The Statement asks whether $C(x)=x^{1-o(1)}$. Since $1\le C(x)\le x$ for
$x\ge561$, this is the same as $\log C(x)/\log x\to1$. The junk values of
`Real.log` and of division at small $x$ do not affect a limit at infinity. The
stated answer is yes, which is `True ↔ P`.

### Checking the page's description

- "the limit of `Real.log (carmichaelCounting x) / Real.log x` as the real $x$
  tends to infinity is $1$": correct.
- "`carmichaelCounting x` is the number of natural numbers $n\le x$ with
  `IsCarmichael n`": correct.
- "`IsCarmichael n` … says that $n$ is a Fermat pseudoprime to every base
  $b\ge1$ coprime to $n$, that is, $n>1$ is composite and $n\mid b^{n-1}-1$ for
  all such $b$, the usual definition": correct, by the $b=1$ step above.
- "an audit patch, which changes `1057.lean` only by writing `IsCarmichael` as
  `_root_.IsCarmichael`": correct for `1057.lean` (D3).
- The cited commit `6fbb54f2…`: its `1057.lean` differs from the task tree's in
  the module-system lines (D6) as well as in the `_root_` change. The page
  mentions only the latter; the former changes nothing.
- "the file's last change": not checkable within the read set, which excludes
  formal-conjectures history.

### Checklist

Erdos checklist:

- Quantifiers and scope: pass. A limit over real $x\to\infty$, matching
  $o(1)$ as $x\to\infty$.
- Circularity: not applicable.
- Model and convention changes: pass. The `ncard` of a finite set and the
  standard Carmichael predicate.
- Finite and statistical overreach: not applicable.
- Uniformity: not applicable.
- Extremal conclusions: not applicable.
- Consequences and composition: pass. "Since $1\le C(x)\le x$ for $x\ge561$,
  the limit … is exactly $C(x)=x^{1-o(1)}$" and "So the formal target is the
  problem's question with the same quantity, limit and polarity" both hold.
- Computation: not applicable.
- Reproduction: not applicable. The sentence on the proof file's size and
  imports is about the proof and was not checked.
- Source and verdict fidelity: pass. Every description of the statement, the
  definition and the patch was checked against the files.

Canonical failure modes:

- "almost all" upgraded to "all": not found.
- Induction presupposing termination: not applicable.
- Heuristics as proofs: not applicable.
- Circular use of an equivalent statement: not applicable.
- Exceptional sets dropped from density arguments: not found; the counting
  function counts every Carmichael number up to $x$.
- Finite verification beyond base cases: not applicable.
- Relaxed or averaged system: not applicable.

Named patterns:

- Model-class transport instead of entailment: not found; the two Carmichael
  definitions were related by entailment both ways.
- Uniformity from finitely many instances: not applicable.
- Extremal claims in their own units: not applicable.
- Consequence sentences are claim surfaces: both "so" sentences survive.
- Carry hypotheses actually used: pass; the bound $C(x)\ge1$ needs
  $x\ge561$, and the page states it.
- A composition inherits its unproved premises: not applicable at statement
  level.
- Reproducibility notes are claims: the proof-file statistics (393,097 lines,
  about 17.7 MB, no import statement) are such notes; the file is outside the
  read set, so they were not checked.
- Verifier quotations are claims: "Conjectures.io's record prints the target
  with the answer `True`" characterizes an outside record, which is outside
  the read set; not checked, though D2 gives the same result.
- Verdict words spelled in full: complied with.
- Certified-bracket functions: not applicable.
- Harness leg with no failing input: not applicable.
- Gate reading caches: not applicable.

### Weakest steps

1. Which `IsCarmichael` is meant. Mathlib `d13f23b…` and `065356…` define
   `Nat.IsCarmichael`, and the file opens `Nat`. The patch's `_root_` picks the
   formal-conjectures definition; the two are equivalent, so neither choice
   changes the set.
2. The $b=1$ step that makes the predicate imply compositeness.
3. The equivalence of $\log C(x)/\log x\to1$ with $C(x)=x^{1-o(1)}$, which
   needs $1\le C(x)\le x$ for large $x$.

### Strongest attack

The attack looked for a junk value or a degenerate case that makes the limit
say something else. A predicate vacuous for some $n$ would admit $0$, $1$ or
primes; the base $b=1$ excludes them. Natural subtraction could make
$b^{n-1}-1$ zero and the divisibility trivial, but only for $b=0$, which is
excluded. An infinite counted set would make `ncard` zero, but the set is
bounded. `Real.log 0 = 0` and division by zero act only for small $x$. A name
clash with Mathlib's `Nat.IsCarmichael` would only swap in an equivalent
predicate. All attacks failed.

### Premises

- Consumed corpus claims: none. No batch order is needed.
- External interfaces: the definitions in "Definitions relied on" (read in
  full); the fact that $561$ is a Carmichael number (Korselt's criterion:
  $561=3\cdot11\cdot17$ and $2$, $10$, $16$ divide $560$), checked by hand.
- Explicit assumptions A1, A2 and A3, as stated under F1.

### Verdict and grading

**refutation-failed.** The target is the problem's question with the
affirmative answer, and the page describes the statement, the definition and
the patch rightly. Limitations: the proof-file statistics, the outside record
and the commit history were not checked.

## Assignment defects and other disclosures

- No assignment defect affects a verdict. No consumed corpus claim was found.
- The assignment says the replay was built with
  `weak.google.answer = "always_true"`. None of the three port diffs sets it,
  and the assignment does not say where it is set. The option's default is the
  same value (D2), so the targets do not depend on it.
- Patch `7af5c264…` leaves the postpone library in the F2 to F4 task tree
  (D5). In that tree, which option governs the problem files was not
  established. The replay removes the library, and the claims are judged
  there.
- The F5 task manifest, unlike the other three, names no tree id. The link
  between that task and tree `4b69a7dc…` rests on the assignment.
- Exposure: the repository's root agent-instruction file reached the
  reviewer's context automatically (see "Exclusions and exposure"). It holds
  no text about this subject.
