---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/review
title: "Statement-fidelity review of the Problem 1132 target"
desc: |
  The reviewer's report of 2026-12-02 on whether the Lean target of the
  Problem 1132 formalization says what the claim page says: verdict
  refutation-failed, with a finding on the target, on the consequence for the
  first question and on each Covers sentence.
created: 2026-12-02T23:39:55Z
updated: 2026-12-02T23:39:55Z
---

# Statement-fidelity review of the Problem 1132 target

***

## Subject and independence

**Reviewer.** An independent statement-fidelity reviewer under a charge to
refute. The reviewer worked in a fresh context, isolated from the authors and
their working context, and was given only the assignment. The reviewer took no
part in writing the claim, the problem page or the Lean development, and had not
seen the context in which they were written. Model: Claude Opus 5.5.

**Date of examination.** 2026-12-02 (UTC), after the freeze time
2026-12-02T23:09:56Z.

**Frozen corpus subject**, frozen 2026-12-02T23:09:56Z:

```
library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/assets/statement_fidelity/mathematical_subject.md
library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/assets/statement_fidelity/Challenge.lean
```

The first file holds the problem's Statement and Formulation and the claim's
Claim and Covers paragraphs. The second is the external statement file.

**External source.** The public repository `plasma-ai/erdos-1132` at commit
`62bb47d2a37462e6416a67465f900bfda8cbbb60`, on Lean and Mathlib `v4.35.0`, read
in an extracted, built copy. This is the external version the review relies on.

**Claim scope and convention.** The claim is the text of the Claim and Covers
paragraphs, read against the problem's Statement and Formulation. Its one Lean
target is `Erdos1132.nested_unbounded_excess` of `Challenge.lean`. The
conventions are those the Lean files fix (row $n$ is `nodes 0, …, nodes (n-1)`;
the value at $n=0$; `Real.log 0 = 0`; the comeager set taken in the subtype
$(-1,1)$ with its subspace topology). The assignment adds none.

**Independent reasoning and code.** The reasoning is in this report. One Lean
file of the reviewer's own backs the probes P1 to P8 cited below:

```
library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/util/E1132FidelityProbes.lean
```

It imports the external development's `Solution` module and Mathlib, copies the
definition and the target statement of `Challenge.lean` word for word into the
namespace `Probe`, and proves:

- P1 `lebesgue_eq_statement_module`: the copied definition is, by `rfl`, the
  definition `Erdos1132.lebesgue` of the development's statement module.
- P2 `challenge_target`: the copied target statement of `Challenge.lean` is
  proved by the term `Erdos1132.nested_unbounded_excess` of `Solution.lean`.
- P2' `challenge_target_subspace`: the same statement with the topology on
  $(-1,1)$ written out as `instTopologicalSpaceSubtype`, the topology induced
  from $\mathbb R$.
- P3 `lebesgue_eq_product_formula`: for every `v : Fin n → ℝ` and `t`,
  `lebesgue v t` equals
  $\sum_k\bigl|\prod_{i\ne k}(t-v_i)\big/\prod_{i\ne k}(v_k-v_i)\bigr|$.
- P4 `lebesgue_row_zero`, `lebesgue_row_one`, `parse_check`: the excess is $0$
  at $n=0$; the Lebesgue function of one node is $1$; and
  `2 / Real.pi * Real.log n` parses as $(2/\pi)\log n$.
- P5 `tail_unbounded_iff_limsup_eq_top`: for `f : ℕ → ℝ`,
  `(∀ M : ℝ, ∀ N : ℕ, ∃ n ≥ N, M < f n)` holds exactly when
  `Filter.limsup (fun n => (f n : EReal)) atTop = ⊤`.
- P6 `residual_neBot`: the residual filter of the subtype $(-1,1)$ is proper.
- P7 `hypotheses_satisfiable`: some injective sequence takes values in
  $[-1,1]$.
- P8 `formulation_first_question_of_target`: from the target's statement alone,
  taken as a hypothesis over all sequences, follows
  `∃ c : ℝ, ∀ nodes, Injective nodes → (∀ i, nodes i ∈ Icc (-1) 1) →
  ∃ x ∈ Ioo (-1) 1, ∀ N, ∃ n ≥ N, 2/π · log n - c < lebesgue … x`,
  with $c=0$; `formulation_first_question` instantiates it with P2.

Rerun from the corpus root, with `<tree>` a built checkout of the external
source at the commit above:

```
lake +leanprover/lean4:v4.35.0 -d <tree> env lean library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/util/E1132FidelityProbes.lean
```

The `+leanprover/lean4:v4.35.0` selector picks the tree's pinned toolchain. Run
from a directory whose default toolchain differs, the same command without it
stops with "incompatible header" on the tree's compiled `Solution` module. The
run printed exactly these four lines, with no warning or error, and exited 0:

```
'Probe.lebesgue_eq_product_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.tail_unbounded_iff_limsup_eq_top' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.residual_neBot' depends on axioms: [propext, Classical.choice, Quot.sound]
'Probe.formulation_first_question_of_target' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Independence record.** Allowed material: the assignment; the two files of the
frozen subject; in the external tree `Challenge.lean`, `Solution.lean`,
`Erdos1132/Statement.lean` and `Erdos1132/FinalAssembly.lean`; the pinned
Mathlib and Lean core sources for the names the targets reach; and, at the
corpus commit of 2026-12-02T23:09:56Z, `docs/verification.md` in full,
`docs/anatomy.md` sections "Tiers" and "Problems and claims", and
`docs/lean_authoring.md` sections "Statement fidelity and data discipline" and
"Statement fidelity and validation".

Actually read: all of the allowed corpus and external files above, in full; the
named rule-page sections, and `docs/verification.md` in full. The Mathlib and
core files read are listed under Premises. The other sections of
`docs/anatomy.md` and `docs/lean_authoring.md` were not read.

The frozen subject was read at its paths on the examination date. The corpus
copy of `Challenge.lean` compared byte for byte equal to the external tree's
`Challenge.lean`. Nothing seen indicates a change since the freeze.

Exposure. No excluded text reached the review. These facts are disclosed so
that the grader can rule on them:

- The module documentation of `Challenge.lean` carries links to
  erdosproblems.ai, erdosproblems.com and a `formal-conjectures` file, and names
  a script `scripts/StatementCheck.lean` and a checker called Comparator. None
  was followed, opened or run.
- A directory listing, made to locate the report folder, showed the names of the
  entries of the card's `evidence/` and `evidence/verify/` folders (an index
  page in each, `assets`, `util`, `verify`, and a file named
  `replay_receipt.md`). None was opened.
- `Erdos1132/FinalAssembly.lean`, which the assignment allows, states the row-2
  consequence as its own theorem and names internal modules and lemmas of the
  development. Those modules were not opened. The probe file imports `Solution`,
  so Lean loads the compiled forms of the modules it depends on; their sources
  were not read.

No web search, message or contact took place.

## Restatement

### Definitions unfolded to imported names

- `Erdos1132.lebesgue v t` (`Challenge.lean`; the same text in
  `Erdos1132/Statement.lean`) is
  $\sum_{i:\mathrm{Fin}\,n}\lvert \mathrm{eval}_t(\mathrm{basis}\ \mathrm{univ}\
  v\ i)\rvert$.
- `Lagrange.basis s v i` is $\prod_{j\in s\setminus\{i\}}$
  `basisDivisor (v i) (v j)`, and `Lagrange.basisDivisor x y` is
  `C (x - y)⁻¹ * (X - C y)`. Evaluated at $t$, the basis polynomial is
  $\prod_{j\ne i}(t-v_j)(v_i-v_j)^{-1}$. In a field Lean sets $0^{-1}=0$, which
  is reached only when $v_i=v_j$ for some $j\ne i$.
- So `lebesgue v t` is
  $\sum_k\bigl|\prod_{i\ne k}(t-v_i)/\prod_{i\ne k}(v_k-v_i)\bigr|$ for every
  `v` (P3), the Statement's formula. When `v` is injective, no denominator
  vanishes and the expression is the Statement's $L_n(t)$.
- Row $n$ is `fun i : Fin n => nodes i.val`, the nodes
  $\mathrm{nodes}(0),\dots,\mathrm{nodes}(n-1)$. With $x_k=\mathrm{nodes}(k-1)$
  these are the first $n$ terms $x_1,\dots,x_n$.
- `Real.log x` is $0$ at $x=0$ and otherwise the inverse of `exp` at $\lvert
  x\rvert$, so `Real.log n` is the natural logarithm for $n\ge1$.
  `Real.pi` is twice the zero of `cos` in $[1,2]$, that is $\pi$. The term
  `2 / Real.pi * Real.log n` is $(2/\pi)\log n$ (P4).
- At $n=0$ the sum is empty and `Real.log 0 = 0`, so the excess is $0$ (P4). At
  $n=1$ the Lebesgue function is $1$ and $\log 1=0$.
- `Set.Ioo a b` is $\{x: a<x<b\}$ and `Set.Icc a b` is $\{x: a\le x\le b\}$.
  `Function.Injective f` says $f(a_1)=f(a_2)\Rightarrow a_1=a_2$.
- `residual X` is `Filter.countableGenerate {t | IsOpen t ∧ Dense t}`: a set
  belongs to it exactly when it contains a countable intersection of dense open
  sets (`mem_residual_iff`). `IsMeagre s` is `sᶜ ∈ residual X`, and a set is
  meagre exactly when it lies in a countable union of nowhere dense sets
  (`isMeagre_iff_countable_union_isNowhereDense`). So `residual X` is the filter
  of comeager subsets of $X$, in any topological space.
- Here $X$ is the subtype `↥(Set.Ioo (-1 : ℝ) 1)` with
  `instTopologicalSpaceSubtype`, the topology induced by the inclusion into
  $\mathbb R$ (P2').
- `∀ᶠ x in F, p x` means `{x | p x} ∈ F`. So `∀ᶠ x in residual X, p x` says that
  some comeager $G\subseteq X$ has $p$ at each of its points.

### The target in ordinary words

`Erdos1132.nested_unbounded_excess`: Let $(\mathrm{nodes}(i))_{i\ge0}$ be an
injective sequence of reals, each in $[-1,1]$. Then there is a set
$G\subseteq(-1,1)$, comeager in $(-1,1)$ with its subspace topology, such that
for every $x\in G$, every real $M$ and every $N\in\mathbb N$ there is $n\ge N$
with $L_n(x)-\frac2\pi\log n>M$. Here $L_n$ is the Lebesgue function of
$\mathrm{nodes}(0),\dots,\mathrm{nodes}(n-1)$, with the value $0$ at $n=0$.

By P5 the condition on $x$ is exactly
$\limsup_{n\to\infty}\bigl(L_n(x)-\frac2\pi\log n\bigr)=+\infty$ in the extended
reals, with the row $n=0$ included.

### The claim in ordinary words

Claim, first part: for every sequence $x_1,x_2,\dots$ of distinct points of
$[-1,1]$, with $L_n$ the Lebesgue function of its first $n$ terms, some comeager
$G\subseteq(-1,1)$ has
$\limsup_n\bigl(L_n(x)-\frac2\pi\log n\bigr)=+\infty$ at every $x\in G$.

Claim, consequence: $G$ is not empty, so for every such sequence some
$x\in(-1,1)$ has $L_n(x)>\frac2\pi\log n$ for infinitely many $n$. This is the
bound of the first question with the absolute constant $0$.

Covers: in the Formulation's reading (one absolute constant for every sequence)
the first question has the answer yes, with the constant $0$. The claim is for
the prefixes of one sequence. It does not address triangular arrays with
independently chosen rows. It does not claim the second question, since a
comeager set can have measure zero.

The Formulation's reading of the first question: is there an absolute $c$ such
that every sequence has a point $x\in(-1,1)$ with
$L_n(x)>\frac2\pi\log n-c$ for infinitely many $n$?

## Findings on the claim table and the Covers paragraph

### Row 1: the comeager limsup statement and `Erdos1132.nested_unbounded_excess`

Finding: **faithful.** The target states this sentence exactly.

- Objects. The sequence is `nodes : ℕ → ℝ` with $x_k=\mathrm{nodes}(k-1)$. The
  Lebesgue function is `lebesgue` of row $n$, equal to the Statement's
  $\sum_k\lvert l_k(x)\rvert$ by P3. The logarithm is natural and the constant
  is $2/\pi$.
- Hypotheses. "Distinct points" is `Function.Injective nodes`; "of $[-1,1]$" is
  `∀ i, nodes i ∈ Set.Icc (-1) 1`, the closed interval. Nothing is added: the
  hypotheses are satisfiable (P7), and injectivity is what the Statement's
  $l_k$ needs for every $n$. Nothing is dropped.
- Quantifiers. The comeager set comes after the sequence and before $x$, $M$
  and $N$, as in the claim, where $G$ may depend on the sequence and not on
  $x$.
- Set and topology. The points range over the open interval $(-1,1)$.
  "Comeager subset of $(-1,1)$" is read in the subspace $(-1,1)$, which is the
  target's topology (P2'). No other reading disagrees: a subset of $(-1,1)$ is
  never comeager in $\mathbb R$, and for $G\subseteq(-1,1)$ being comeager in
  $[-1,1]$ is the same as being comeager in $(-1,1)$, since $\{-1,1\}$ is
  nowhere dense in $[-1,1]$ and $(-1,1)$ is open and dense there.
- Conclusion. $\limsup=+\infty$ is equivalent to the target's
  `∀ M, ∀ N, ∃ n ≥ N, M < excess` (P5). The strict `<` against a weak one is
  immaterial while $M$ ranges over $\mathbb R$.
- Exceptional cases. The meagre exceptional set is kept, as `∀ᶠ` over the
  residual filter. The row $n=0$ has a junk value $0$ that changes one term of
  the sequence, and P5's predicate does not depend on finitely many terms. The
  $0^{-1}$ convention is never reached under injectivity.
- `Solution.lean` proves this statement. Its theorem text equals that of
  `Challenge.lean` apart from the proof term. `Erdos1132/Statement.lean` defines
  `lebesgue` with the same text, and P1 and P2 confirm the match in Lean.

### Row 2: the consequence sentences

Finding: **follows from the target as Lean states it, and is the first
question's bound in the Formulation's reading.**

- "A comeager subset of $(-1,1)$ is not empty." True. $(-1,1)$ is a nonempty
  open subset of $\mathbb R$, hence a Baire space (`IsOpen.baireSpace`), so
  every comeager subset is dense and nonempty. In Lean the residual filter of
  the subtype is proper (P6). The target's `∀ᶠ` therefore yields a point and is
  not vacuous.
- "So for every such sequence there is a point $x\in(-1,1)$ with
  $L_n(x)>\frac2\pi\log n$ for infinitely many $n$." True. Take $x\in G$ and
  $M=0$: for every $N$ some $n\ge N$ has $L_n(x)>\frac2\pi\log n$. The
  inequality is strict, as in the question. A witness with $N\ge1$ has
  $n\ge1$, so the row $n=0$ plays no part; at $n=0$ the inequality reads
  $0>0$ and fails anyway.
- "The bound of the first question holds with the absolute constant $0$."
  True. P8 derives the Formulation's reading, with $\exists c$ before
  $\forall$ sequences, from the target's statement alone, using only Mathlib's
  Baire category theorem besides it. The constant $0$ does not depend on the
  sequence or on $x$.
- `Erdos1132/FinalAssembly.lean` also states this consequence as
  `Erdos1132.exists_frequently_above_log`. That theorem is not a target of
  `Challenge.lean`, and P8 does not use it.

### Covers paragraph

1. "The first question of Problem 1132, in the reading the problem page's
   Formulation records, one absolute constant for every sequence: the answer is
   yes, with the constant $0$." **True of the target** (Row 2, P8). Here "every
   sequence" means every sequence for which the Statement's $L_n$ are all
   defined. Those are exactly the sequences of distinct terms, since a repeated
   term makes a denominator of $l_k$ vanish for all larger $n$. So the target's
   injectivity hypothesis restricts nothing the question asks about. The
   absolute reading is the strongest of the readings the Formulation lists. A
   yes in it gives yes when the constant may depend on the sequence or on $x$.
   The sentence does not say so, which leaves it accurate.
2. "The claim is for the first $n$ terms of one sequence, as the Statement
   poses the question." **True.** Row $n$ is the prefix
   `fun i : Fin n => nodes i.val` of the one sequence `nodes`.
3. "It does not address Erdős's question for triangular arrays whose rows are
   chosen independently." **True.** The target quantifies over sequences only.
   Its rows are nested prefixes, and it asserts nothing about arrays whose rows
   are not.
4. "It does not claim the second question: a comeager set can have measure
   zero, so the claim says nothing about almost every $x$." **True.** The target
   has no measure-theoretic conclusion. A comeager subset of $(-1,1)$ can be
   null. For example, enumerate the rationals of $(-1,1)$ as $q_j$ and let
   $U_k=(-1,1)\cap\bigcup_j(q_j-2^{-j-k},q_j+2^{-j-k})$. Then $\bigcap_kU_k$
   is a dense $G_\delta$ of measure at most $\inf_k 2^{2-k}=0$. At points of
   $G$ the target does give $\limsup_n L_n(x)/\log n\ge2/\pi$. Since $G$ may be
   null, that gives nothing almost everywhere, as the sentence says.

No sentence of the Claim or Covers paragraph needs changing.

## Checklist

### Erdos audit checklist

- **Quantifiers and scope: pass.** Comeager, not almost all, and the Covers
  paragraph disclaims the almost-everywhere question. The limsup ("infinitely
  often") matches `∀ N, ∃ n ≥ N`. It is not a liminf and not an eventual
  statement. The meagre exceptional set is kept. The boundary cases are the row
  $n=0$ (harmless, P5), $x$ in the open interval, and nodes in the closed one,
  all as in the Statement.
- **Circularity: not applicable.** This review compares statements. The P8
  derivation of the consequence uses the target and Mathlib's Baire theorem and
  assumes no form of its conclusion. Whether the target's proof is circular
  belongs to the separate mechanical record and the proof, which are not under
  review.
- **Model and convention changes: pass.** Every Lean convention the target
  reaches was checked against the claim's object: `Lagrange.basis` (P3), the
  $0^{-1}$ convention (unreached), `Real.log 0` (harmless), the subtype
  topology (P2'), and `residual` as the comeager filter. No relaxed or abstract
  system stands in for $L_n$.
- **Finite and statistical overreach: not applicable.** No finite verification
  or statistical evidence is offered for the claim. The probes are proofs, not
  samples.
- **Uniformity: pass.** The constant $0$ is chosen before the sequence (P8). The
  target has no hidden constant, and $M$ ranges over all reals at each point of
  one set $G$.
- **Extremal conclusions: pass.** The one extremal conclusion,
  $\limsup=+\infty$, was checked in its own units: P5 proves it equivalent to
  the target's predicate using Mathlib's `Filter.limsup` in `EReal`.
- **Consequences and composition: pass.** The two consequence sentences and the
  first Covers sentence were attacked separately (Row 2, P6, P8). The one
  interface they add, non-emptiness of comeager sets, is supplied by
  `IsOpen.baireSpace`.
- **Computation: not applicable.** No numerical computation is involved. The
  Lean probes are kernel-checked proofs and depend only on `propext`,
  `Classical.choice` and `Quot.sound`.
- **Reproduction: pass for this review's own check.** The rerun line above was
  run verbatim from the file in the corpus tree, with the output shown. The
  external tree's own reproducibility notes (Comparator, a statement-check
  script) are outside the claim and the read set, and were not rerun.
- **Source and verdict fidelity: pass.** The Covers paragraph's account of the
  Statement and the Formulation (the Formulation's reading, nested prefixes,
  triangular arrays, the second question) was checked against
  `mathematical_subject.md`. It strengthens nothing.

### Shared canonical failure modes

- "Almost all" quietly upgraded to "all": **not present.** The claim says
  comeager and disclaims almost all.
- Induction that presupposes termination: **not applicable**, as no statement
  involves induction.
- Probabilistic or averaging heuristics presented as proofs: **not
  applicable.**
- Circular use of a statement equivalent to the claim: **not present** in the
  consequence derivation (P8). The proof is not under review.
- Exceptional sets dropped from density arguments: **not present.** The meagre
  exceptional set stays in the target, and the consequence uses one point of
  $G$ and no density argument.
- Finite verification cited as more than base-case coverage: **not
  applicable.** The finite rows $n=0,1$ were examined only as conventions.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: **not present.** The target is about the actual $L_n$ (P3).

### Shared named patterns

- Model-class transport instead of entailment: **not applicable**, as no axiom
  system is extended. In the same spirit, the definitions were compared by
  entailment (P1, P2, P3), not by their shape.
- Uniformity over an infinite family asserted from finitely many instances:
  **not present.** The constant $0$ is proved for all sequences at once (P8).
- Extremal claims audited in the claim's own units: **pass** (P5).
- Consequence sentences are claim surfaces: **pass.** Each was attacked on its
  own (Row 2 and Covers sentence 1).
- Carry hypotheses actually used by a quantified argument: **pass.**
  Distinctness and the $[-1,1]$ bound are explicit hypotheses of the target and
  sentences of the claim.
- A composition inherits its unproved premises: **pass.** The consequence
  composes the target with the Baire property of $(-1,1)$, which Mathlib
  supplies. Nothing is owed.
- Reproducibility notes are claims: **pass for this report's rerun line.** The
  claim itself carries none.
- Verifier quotations are claims: **not applicable.** The subject quotes no
  verifier, and this check is the grader's.
- Verdict words spelled in full: **complied with.**
- Certified-bracket functions fail loudly: **not applicable**, as there is no
  numeric routine.
- A harness leg with no failing input is decoration: **pass.** Each probe has an
  input that would make it fail:
  - P1 and P2 fail if `Solution.lean` or `Erdos1132/Statement.lean` stated or
    defined anything else.
  - P2' fails under a topology on $(-1,1)$ not definitionally the subspace
    topology.
  - P3 fails if `lebesgue` dropped the absolute value or used another basis.
  - P5 fails with a liminf, or with a fixed bound in place of the quantified
    $M$.
  - P6 fails for a space that is meagre in itself, such as $\mathbb Q$.
  - P8 fails if the target's filter were not proper.
- A gate that reads caches instead of re-running is defective: **disclosed
  limitation.** P1 and P2 read the external tree's compiled modules and do not
  rebuild them. The verdict on the match between `Solution.lean` and
  `Challenge.lean` rests first on the comparison of their source text, which P1
  and P2 corroborate. The build itself is the separate mechanical record's.

## Weakest steps

1. **The target's predicate is the claim's $\limsup=+\infty$, including the row
   $n=0$.** For a real sequence $a_n$, $\limsup a_n=\inf_N\sup_{n\ge N}a_n$ in
   $[-\infty,+\infty]$. This equals $+\infty$ exactly when every tail supremum
   is $+\infty$, that is, when for every $N$ and every real $M$ some $n\ge N$
   has $a_n>M$. That is the target's predicate with
   $a_n=L_n(x)-\frac2\pi\log n$. The claim's sequence starts at $n=1$, and
   Lean's has the extra term $a_0=0$. Changing one term changes no tail
   supremum, so the predicate is the same for both. P5 proves the equivalence
   in Lean. Together with Row 1's quantifier order, this composes into the
   claim's display for every $x\in G$.
2. **The filter is the comeager filter of $(-1,1)$, and it is proper.** By
   `mem_residual_iff` and `isMeagre_iff_countable_union_isNowhereDense`, a set
   is residual exactly when its complement is meagre, which is the definition of
   comeager. The topology is the subspace topology (P2'). Since $(-1,1)$ is an
   open subset of the complete space $\mathbb R$, it is a Baire space. So a
   countable intersection of dense open subsets is dense, and nonempty because
   $(-1,1)$ is nonempty (P6). This step carries the consequence: without it,
   the target's `∀ᶠ` could hold vacuously and give no point $x$.
3. **`lebesgue` of row $n$ is the Statement's $L_n$.** Mathlib's basis
   polynomial for index $k$ over `Finset.univ` is
   $\prod_{i\ne k}(v_k-v_i)^{-1}(X-v_i)$. At $t$ it equals
   $\prod_{i\ne k}(t-v_i)/\prod_{i\ne k}(v_k-v_i)$, the Statement's $l_k(t)$
   (P3). Injectivity of `nodes` makes the row injective, so Lean's $0^{-1}=0$
   never enters. The row `fun i : Fin n => nodes i.val` lists the first $n$
   terms in order, and the absolute values are summed over all $n$ indices.

## Strongest attack

**Attack: the target is empty of content through its filter.** If the type
`↥(Set.Ioo (-1 : ℝ) 1)` carried a topology in which the whole space is meagre,
as $\mathbb Q$ is in itself, then `residual` would be the bottom filter. The
statement `∀ᶠ x in ⊥, p x` holds for every `p`, so the target would be true and
say nothing. The consequence sentence would then not follow from it. A
successful attack would be a proof of `residual (Set.Ioo (-1 : ℝ) 1) = ⊥`, or
an instance on the subtype other than the subspace topology.

**Why it failed.** The topology in the statement is definitionally
`instTopologicalSpaceSubtype`, the topology induced from $\mathbb R$: P2'
restates the target with that instance written out and is accepted. The
subspace $(-1,1)$ is open in the Baire space $\mathbb R$, so
`IsOpen.baireSpace` makes it Baire. P6 proves the residual filter proper, and P8
extracts from the target, for every admissible sequence, a point $x\in(-1,1)$
with $L_n(x)>\frac2\pi\log n$ infinitely often. A discrete topology would not
have made the target vacuous either: it would make `residual` the top filter and
the target stronger. The subtype carries neither.

**Other attacks attempted, all failed.**

- `Solution.lean` proves another statement, or its statement module defines
  `lebesgue` differently. The texts are equal, and P1 and P2 confirm it.
- A junk value decides the target: the empty sum and `Real.log 0 = 0` at
  $n=0$, or $0^{-1}=0$ for repeated nodes. The first affects no tail (P5). The
  second is excluded by injectivity.
- A misread constant: a logarithm other than the natural one, or
  `2 / Real.pi * Real.log n` parsed as $2/(\pi\log n)$. Neither occurs (P4).
- Quantifier order. $G$ is chosen before $M$ and $N$, as in the claim, and the
  constant $0$ before the sequence (P8).
- Strict against weak inequalities, and the interval endpoints. These match
  the claim and the question.
- A hypothesis added or dropped. Injectivity is the Statement's implicit
  requirement, the bound is the Statement's $[-1,1]$, and the hypotheses are
  satisfiable (P7).
- The Covers paragraph overstates: on the second question, on triangular
  arrays, or on the reading of the constant. Each sentence is accurate (Covers
  findings 1 to 4).

## Premises

**Consumed corpus claims.** None. The Claim and Covers paragraphs name no
L-number; the problem page they link is the identification target. No
dependency standing applies, and the claim ledger was not read. The
assignment's "Consumed ledger rows: none" is correct.

**Explicit assumptions.**

- The supplied Lean files are the files of `plasma-ai/erdos-1132` at commit
  `62bb47d2a37462e6416a67465f900bfda8cbbb60`. A separate mechanical record
  compares them, and this review does not.
- For P1 and P2 only: the compiled modules of the extracted tree correspond to
  its sources. The verdict does not rest on this assumption (see the checklist).

**External development, read at statement depth** (proof text not audited):

- `Challenge.lean`: `Erdos1132.lebesgue` (definition) and
  `Erdos1132.nested_unbounded_excess` (statement; its proof is `sorry` by
  design). The module documentation's conventions were read and agree with the
  claim.
- `Erdos1132/Statement.lean`: `Erdos1132.lebesgue` (definition, same text).
- `Solution.lean`: `Erdos1132.nested_unbounded_excess` (statement, same text).
- `Erdos1132/FinalAssembly.lean`: the statements of
  `nested_unbounded_excess_proved`, `exists_frequently_above_log_of_residual`,
  `exists_frequently_above_log`, `continuous_lebesgue` and
  `nested_unbounded_excess_iff_interval`, read and not relied on.

**Mathlib** (paths relative to the Mathlib package folder; definitions and
statements read, proofs not audited):

- `Mathlib/LinearAlgebra/Lagrange.lean`: `Lagrange.basisDivisor`,
  `Lagrange.basis`, `Lagrange.basisDivisor_self`, `Lagrange.eval_basis_self`,
  `Lagrange.eval_basis_not_at_node`.
- `Mathlib/Topology/GDelta/Basic.lean`: `residual`,
  `countableInterFilter_residual`, `residual_of_dense_open`,
  `residual_of_dense_Gδ`, `mem_residual_iff`, `IsNowhereDense`, `IsMeagre`,
  `isMeagre_iff_countable_union_isNowhereDense`.
- `Mathlib/Order/Filter/CountableInter.lean`: `Filter.CountableGenerateSets`,
  `Filter.countableGenerate`.
- `Mathlib/Topology/Baire/Lemmas.lean`: `dense_iInter_of_isOpen`,
  `mem_residual`, `eventually_residual`, `dense_of_mem_residual`,
  `IsOpen.baireSpace`.
- `Mathlib/Topology/Baire/LocallyCompactRegular.lean` and
  `Mathlib/Topology/Baire/CompleteMetrizable.lean`: the declaration lines of the
  instances `BaireSpace.of_t2Space_locallyCompactSpace` and
  `BaireSpace.of_completelyPseudoMetrizable`, through which $\mathbb R$ is a
  Baire space.
- `Mathlib/Topology/Defs/Induced.lean`: `instTopologicalSpaceSubtype`.
- `Mathlib/Analysis/SpecialFunctions/Log/Basic.lean`: `Real.log`,
  `Real.log_zero`, `Real.log_one`, `Real.log_exp`.
- `Mathlib/Analysis/SpecialFunctions/Trigonometric/Basic.lean`: `Real.pi`.
- `Mathlib/Order/Interval/Set/Defs.lean`: `Set.Ioo`, `Set.Icc`.
- `Mathlib/Order/LiminfLimsup.lean`: `Filter.limsup`,
  `Filter.frequently_lt_of_lt_limsup`, `Filter.eventually_lt_of_limsup_lt`.
- `Mathlib/Data/EReal/Basic.lean`: `EReal.coe_lt_coe_iff`, `EReal.coe_lt_top`,
  `EReal.lt_iff_exists_real_btwn`.
- `Mathlib/Order/Filter/AtTopBot/Basic.lean`: `Filter.eventually_atTop`,
  `Filter.frequently_atTop`.
- `Mathlib/Order/Filter/Basic.lean`: `Filter.Eventually.exists`.
- `Mathlib/Algebra/Polynomial/Eval/Defs.lean`: `Polynomial.eval_prod`.
- `Mathlib/Algebra/BigOperators/Group/Finset/Defs.lean`:
  `Finset.prod_div_distrib`.

Further Mathlib lemmas appear only inside the probe proofs. The kernel checks
them, and no finding rests on their wording.

**Lean core** (paths relative to the Lean source root):
`Init/Data/Function.lean`, `Function.Injective` (definition);
`Init/Prelude.lean`, `Fin` (structure).

**Batch acceptance order.** None; this is a single claim.

## Verdict and grading

**Verdict: refutation-failed.** The one target,
`Erdos1132.nested_unbounded_excess`, states Row 1's sentence faithfully. The
statement that `Solution.lean` proves is the one `Challenge.lean` writes. The
Row 2 consequence follows from the target as Lean states it, with its subspace
topology, and it is the first question's bound in the Formulation's reading,
with the absolute constant $0$. Each asserting sentence of the Covers paragraph
is true of the target and claims neither more nor less than it supports. No
sentence of the claim needs a replacement.

**Limitations.**

- This review does not judge whether the proof is correct, how the build or
  kernel replay went, or whether the result is new.
- The Comparator check and the statement-check script that the external module
  documentation mentions were neither read nor rerun.
- The development's second theorem, about almost every $x$, is not reviewed.
- Probes P1 and P2 rely on the extracted tree's compiled modules as built.
- The probe command needs the tree's pinned toolchain, selected explicitly as
  shown.
