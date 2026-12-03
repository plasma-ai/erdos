---
name: integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity/review
title: "Statement-fidelity review of the fixed-base sunflower theorem (Problem 20)"
desc: |
  The reviewer's report of 2026-12-03 on whether the Lean theorem
  erdosRadoSunflower of the OpenAI release says what the Problem 20 claim page
  says: verdict refutation-failed, the ported statement found to be the
  release's, and the Statement found answered in full.
created: 2026-12-03T09:01:24Z
updated: 2026-12-03T09:01:24Z
---

# Statement-fidelity review of the fixed-base sunflower theorem (Problem 20)

***

## Subject and independence

**Reviewer.** An independent statement-fidelity reviewer charged to refute,
working in a fresh context. The reviewer took no part in writing the claim, the
problem page or either Lean development, and had not seen the context in which
they were written. The reviewer was given only the assignment and operating
instructions that say where its files lie. The model is Claude Opus 5.5. A
grader distinct from the reviewer and the authors grades this report.

**Date of examination.** 2026-12-03 (UTC).

**Frozen subject.** As of 2026-12-03T08:27:30Z:

- `library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/assets/sunflower_fidelity/mathematical_subject.md`:
  the Statement of Problem 20 and the Claim, Covers and Formalization
  paragraphs of its claim page.
- `library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/assets/sunflower_fidelity/Challenge.lean`:
  the release's challenge file for the theorem.

**External source.** The public repository `openai/math` at commit
`3344da59991ed94f9ba711217b29c1d760badfa6`: its file
`lean/OAI/Combinatorics/Sunflower/FixedBase.lean`, and its challenge file
`lean/ComparatorChallenges/Sunflower.lean`, which is the `Challenge.lean`
above. The copy that was built is the port of that development to Lean and
Mathlib `v4.35.0`, vendored under `vendor/OAI/` in the public repository
`plasma-ai/erdos-535` at commit `f71f5b894d008b4ddafe13754b350b7fb3417692`. Of
that tree this review read one file,
`vendor/OAI/OAI/Combinatorics/Sunflower/FixedBase.lean`, and checked its own
Lean files against the tree's built copy, on Lean `v4.35.0` and the Mathlib
revision the tree pins.

**Claim scope and convention.** The claim is the text of the Claim, Covers and
Formalization paragraphs, read against the Statement. Its Lean target is
`OAI.Combinatorics.Sunflower.erdosRadoSunflower`, as `Challenge.lean` states it
and as the ported file states it. This review rules on the sentence of the
Formalization paragraph that says what the theorem states and the sentence
after it, on each asserting sentence of the Covers paragraph, on whether the
ported statement is the challenge statement, and on the scope. The Lean files
fix their own conventions; the assignment adds none. Outside the review are the
proofs, the manuscript's theorem and its bound, priority and novelty, and what
the Formalization paragraph says about the release beyond the statement (its
toolchain, Comparator configuration, module count, keyword search and the
account of the port).

**Independent reasoning and code.** The reasoning is in this report. Two Lean
files of the reviewer's own, in `util/` beside this report, check the
statements mechanically; section "Retained Lean checks" gives their paths,
what each does, the commands and what they printed.

### Independence record

- **Separation.** The reviewer worked only from the assignment, in a context
  that held no authoring material, plans, earlier verdicts or advocacy. No
  message was sent or received during the review, no web or repository search
  was made, and no other agent was started.
- **Allowed material.** The assignment; the two subject files in full; in the
  external tree, `vendor/OAI/OAI/Combinatorics/Sunflower/FixedBase.lean` and no
  other file; the source of the pinned Mathlib and of Lean's core library, for
  the names the targets reach; and, at the corpus commit of
  2026-12-03T08:27:30Z, `docs/verification.md` in full, `docs/anatomy.md`
  sections "Tiers" and "Problems and claims", and `docs/lean_authoring.md`
  sections "Statement fidelity and data discipline" and "Statement fidelity and
  validation".
- **Material read.** The assignment and the operating instructions; the two
  subject files and the ported file, in full (the proof text visible in the
  ported file's 59 lines was not audited); `docs/verification.md` in full, and
  the named sections of the other two rule pages, whose lists of headings the
  reviewer printed to find those sections; and, in Mathlib and Lean core, the
  files and declarations listed under "Premises".
- **Compiled modules.** `util/PortedStatement.lean` imports the ported module,
  so Lean loaded the compiled modules of the vendored development. Only the
  elaborated type of the target was inspected; no source of any other module
  was opened.
- **Frozen subject.** The two subject files were read at their paths in the
  corpus working tree on the examination date, after the freeze time. The
  assignment allows no git command on them, so they were not compared with the
  commit. Their content is what the assignment describes: the Statement and
  the three paragraphs, each under the heading of the page it was cut from, and
  a challenge file with one theorem and a `sorry`.
- **Exposure.** Three events, disclosed for the grader's ruling.

  1. The working environment placed the repository's root agent-instruction
     file and an organization-wide instruction file into context at the start.
     Both hold general rules for repository work and nothing about Problem 20,
     the claim, the release or the port.
  2. To check that this report's folder existed, the reviewer listed the
     card's `evidence/verify/` folder once. The listing showed four entry
     names: `_index.md`, `comparator_record.md`, `statement_fidelity` and
     `sunflower_target.md`. None of them was opened, and no content of them
     was read. No attack in this report was chosen because of them.
  3. A first attempt to open the subject under a wrong file name in the same
     folder returned "file does not exist"; nothing was read.

## Restatement

### The target's definitions, unfolded

The ported statement and the challenge statement elaborate to the same term
(section "Strongest attack"), so one unfolding serves both. The statement is

```lean
theorem erdosRadoSunflower (r : ℕ) (hr : 3 ≤ r) :
    ∃ C : ℕ, 1 ≤ C ∧ ∀ (k : ℕ) (α : Type u) (F : Finset (Finset α)),
      (∀ A ∈ F, A.card = k) → C ^ k < F.card →
      ∃ G ⊆ F, G.card = r ∧ ∃ K : Finset α,
        ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K
```

with `open scoped Classical` in force. Its names unfold as follows.

- `Finset α` (structure `Finset`, `Mathlib/Data/Finset/Defs.lean`) is a
  multiset of elements of `α` without duplicates: a finite subset of `α`. A
  `Finset (Finset α)` is a finite set of finite subsets, so its members are
  distinct by construction.
- `A ∈ F` is membership through `Finset.instSetLike`; `Finset.mem_def` says it
  is membership in the underlying multiset.
- `A.card` is `Finset.card` (`Mathlib/Data/Finset/Card.lean`), the multiset
  cardinality of the underlying multiset, which for a duplicate-free multiset
  is the number of elements.
- `G ⊆ F`: in this Mathlib the `⊆` notation on `Finset` elaborates to `LE.le`
  of `Finset.instPartialOrder` (`Mathlib/Tactic/SetNotationForOrder.lean`; the
  elaborated type shows `LE.le … G F`). `Finset.subset_iff` gives
  `G ⊆ F ↔ ∀ x ∈ G, x ∈ F`, the usual inclusion.
- `∃ G ⊆ F, P` is `∃ G, G ⊆ F ∧ P`, as the elaborated type shows.
- `A ∩ B` is `Inter.inter` through `Finset.instInter`
  (`Mathlib/Data/Finset/Lattice/Basic.lean`), which keeps the elements of `A`
  that lie in `B` (`Multiset.ndinter`, a filter, in
  `Mathlib/Data/Multiset/FinsetOps.lean`); `Finset.mem_inter` gives
  `x ∈ A ∩ B ↔ x ∈ A ∧ x ∈ B`. The instance needs decidable equality on `α`;
  `open scoped Classical` supplies `fun a b => Classical.propDecidable (a = b)`
  (`Init/Classical.lean`, a scoped instance of low priority). `Finset.mem_inter`
  holds for every such instance and finite sets with the same members are
  equal, so the value of `A ∩ B` does not depend on the choice.
- `C ^ k` is natural-number power through `Monoid.toNPow Nat.instMonoid`, whose
  `npow m n` is `n ^ m` (`Mathlib/Algebra/Group/Nat/Defs.lean`). There is no
  default value at stake: `C ≥ 1`, and `C ^ 0 = 1`.
- `<` and `≤` on `ℕ` are `instLTNat` and `instLENat`, the usual order. The
  size condition is strict: "more than `C ^ k` members".
- `α : Type u`: the theorem is universe-polymorphic, one statement for each
  universe level, with `C` chosen inside each.

### The target in ordinary words

For every natural number $r\ge3$ there is a natural number $C\ge1$ with this
property. For every natural number $k$, every type $\alpha$ of the given
universe level, and every finite set $F$ of finite subsets of $\alpha$: if every
member of $F$ has exactly $k$ elements and $F$ has more than $C^k$ members, then
some subfamily $G\subseteq F$ has exactly $r$ members (so $r$ distinct members
of $F$) and some finite set $K$ satisfies $A\cap B=K$ for all distinct
$A,B\in G$. The base $C$ depends on $r$ alone (and the universe level); it is
chosen before $k$, $\alpha$ and $F$.

### The Statement, with its quantifiers

A $k$-sunflower is $k$ distinct sets whose pairwise intersections all equal one
set, which may be empty. $f(n,k)$ is the least $m$ such that every family of
distinct $n$-element sets with at least $m$ members contains a $k$-sunflower.
The question asks whether, for each $k$, there is a real constant $c_k>0$,
depending on $k$ alone, with $f(n,k)<c_k^n$ for every $n$.

Two readings are fixed here. First, the property "every family with at least
$m$ members contains a $k$-sunflower" is upward closed in $m$. So
$f(n,k)<c^n$ holds exactly when some $m<c^n$ has the property, and then $f$
exists. Second, the inequality cannot hold at $n=0$ for any $k\ge1$ and any $c$:
$c^0=1$ forces $m=0$, and the empty family has no $k$-sunflower. So the
Statement is read for $n\ge1$, as the Covers paragraph reads it
(`Review.fails_at_zero` in `util/ChallengeMeaning.lean` proves this).

### The claim's sentences under review

- **Row, first sentence.** The release states the theorem: for every $r\ge3$
  some natural $C\ge1$ works for every $k$, every type $\alpha$ and every
  finite family of $k$-element finite subsets of $\alpha$ with more than $C^k$
  members, giving $r$ distinct members with one common pairwise intersection.
- **Row, second sentence.** $C$ comes before $k$ and the ground type; hence
  $f(n,k)\le C^n+1$ for every $n$, the Statement is answered for $k\ge3$, and
  the manuscript's bound on $\log B_r$ is not stated.
- **Covers.** The Lean theorem covers the whole Statement: for $k\ge3$ it gives
  $f(n,k)\le C^n+1<(C+2)^n$ for $n\ge1$, so $c_k=C+2$ works; $k\le2$ is
  trivial; the theorem gives no bound on the base; the manuscript's bound on
  $\log B_r$ is beyond the Statement and not formalized or covered.

## Findings on the claim table, the Covers paragraph and the scope

### The row of the claim table

**Finding: faithful.** Clause by clause:

- "for every $r\ge3$": `(r : ℕ) (hr : 3 ≤ r)`.
- "there is a natural number $C\ge1$": `∃ C : ℕ, 1 ≤ C ∧ …`.
- "for every $k$, every type $\alpha$ and every finite family $F$ of
  $k$-element finite subsets of $\alpha$": `∀ (k : ℕ) (α : Type u)
  (F : Finset (Finset α)), (∀ A ∈ F, A.card = k) → …`.
- "with more than $C^k$ members": `C ^ k < F.card`, strict.
- "some $r$ distinct members of $F$ have one common pairwise intersection":
  `∃ G ⊆ F, G.card = r ∧ ∃ K, ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K`. A
  subfamily of card $r$ is $r$ distinct members; `Review.subfamily_iff_indexed`
  proves this form equal to the form "an injective $r$-tuple of members with
  one common pairwise intersection".
- "The base is chosen before $k$ and the ground type": in the elaborated type
  `∃ C` stands outside `∀ k α F`.
- "so the theorem gives $f(n,k)\le C^n+1$ for every $n$": a family of at least
  $C^n+1$ members has more than $C^n$; at $n=0$ the bound $f(n,k)\le2$ holds
  too, since a family of $0$-element sets has at most one member.
- "and answers the Statement for $k\ge3$": `Review.problem20_of_challenge`
  derives the Statement for every $k$ from the challenge statement.
- "it does not state the manuscript's bound on $\log B_r$": the target only
  asserts that some $C\ge1$ exists.

Two remarks on precision; neither makes a sentence false.

1. "every type $\alpha$" means every type of one universe level, with $C$
   chosen per level. This is immaterial. A finite family of finite sets has a
   finite union, and an injection of that union into any infinite type
   preserves sizes, distinctness and intersections. So the instance at one
   level already bounds families over every ground set; the reviewer's
   derivation uses level zero.
2. In the second sentence the letter $k$ carries two meanings: the theorem's
   uniformity ("chosen before $k$") and the problem's number of petals
   ("$f(n,k)$", "$k\ge3$"). The Claim paragraph has already fixed the
   dictionary (the manuscript's $(r,k)$ is the $(k,n)$ of Problem 20), and
   under it the sentence is true, but a reader of this sentence alone meets two
   $k$'s. A replacement is offered under "Verdict and limitations".

Outside the verdict: the toolchain `leanprover/lean4:v4.34.1`, the line range
41–48 in the release's file (in the ported file the docstring and statement
occupy lines 45–51) and the family page `lean/docs/379.md` were not given to
the reviewer and are not checked.

### The ported statement and the challenge statement

**Finding: the same statement.** The docstring and statement lines of the two
files are textually identical (challenge lines 11–17, ported lines 45–51). The
contexts differ: the ported file is a module (`module`, `public import`,
`@[expose] public section`), opens `Classical` and `BigOperators` as scoped,
opens `OAI.LinearAlgebra.SpectralBooks` and
`OAI.LinearAlgebra.SpectralBooks.SiteTensor`, imports the vendored development,
and declares `universe u` after another theorem. Any of these could change what
a name, a notation or an instance means. None does. The fully explicit print
of the ported theorem's type is identical, line for line, to the print of the
challenge statement elaborated over Mathlib alone. And the ported type equals,
as a Lean expression, the challenge statement elaborated in the root namespace
of the ported environment, with universe parameters `[u]` on both sides
(section "Retained Lean checks").

An observation outside the verdict: the ported file's third line reads
"Modified for the Lean module system and toolchain compatibility", while the
Formalization paragraph says that "the theorem's file differs from the
release's only in the lines that the Lean module system needs". The reviewer
was not given the release's file and cannot say whether a toolchain change
touches it beyond the module lines. The statement, in any case, is the
challenge statement. The grader may wish to compare the two files.

### The Covers paragraph, sentence by sentence

1. "The whole Statement, through the Lean theorem that the Formalization
   paragraph describes." **Correct**, with the Statement read for $n\ge1$,
   which the next sentence makes explicit and which the Statement requires
   (`Review.fails_at_zero`).
2. "For each $k\ge3$ that theorem gives a natural number $C$ such that every
   family of more than $C^n$ distinct $n$-element sets contains a
   $k$-sunflower, so $f(n,k)\le C^n+1<(C+2)^n$ for every $n\ge1$, and
   $c_k=C+2$ answers the question; …" **Correct.** The theorem at $r=k$ and
   uniformity $n$ gives the first clause for finite families; an infinite
   family contains a finite subfamily of $C^n+1$ members and so a sunflower.
   The inequality $C^n+1<(C+2)^n$ for $n\ge1$ is proved in
   `Review.problem20_of_challenge`. From the bound $f(n,k)\le C^n+1$ alone,
   $C+1$ would not do: at $n=1$, $C^1+1=(C+1)^1$.
3. "… the cases $k\le2$ are trivial, as the Claim paragraph says." **Correct.**
   For $k\le2$, any $k$ distinct members form a $k$-sunflower
   (`Review.small_sunflower`), so $f(n,k)\le k<3\le3^n$ for $n\ge1$. The Claim
   paragraph's reason, that any two distinct sets form a $2$-sunflower, speaks
   to $k=2$; $k=1$ and $k=0$ are as trivial.
4. "The Lean theorem states that some base exists and gives no bound on it."
   **Correct**: the only condition on $C$ is $1\le C$.
5. "The manuscript's bound on $\log B_r$ goes beyond the Statement, is not
   formalized, and is not covered by the Lean theorem." **Correct as far as
   the reviewed material reaches.** The bound goes beyond the Statement, which
   asks only that some $c_k$ exist, and the target does not state it; nor does
   the only other statement in the ported file, `fixedBase_words`, which also
   asserts only that a base exists. Whether no other module of the release
   formalizes it lies outside the read set.

### The scope

**Finding: the Lean theorem answers the question as the Statement poses it, in
full.** The Statement asks: for each $k$, is there $c_k>0$, depending on $k$
alone, with $f(n,k)<c_k^n$ for every $n\ge1$? A sunflower in the Statement is
$k$ distinct sets with one common pairwise intersection, possibly empty; in the
Lean theorem it is a subfamily of $r$ members (distinct by construction) and a
set $K$ that is the intersection of every two distinct members, with no
condition on $K$. These are the same notion (`Review.subfamily_iff_indexed`).
A definition that also asks for nonempty petals ($A\setminus K\ne\emptyset$)
gives the same notion here: for distinct sets of equal size and at least two
of them, a member contained in $K$ would be contained in every other member and
hence equal to it. The theorem gives what is asked:
`Review.problem20_of_challenge` derives, from the challenge statement at
universe level zero, the Statement for every $k$, with $c_k=C+2$ for $k\ge3$
and $c_k=3$ for $k\le2$, over families of distinct $n$-element subsets of any
type. Its axioms are `propext`, `Classical.choice` and `Quot.sound` only; it
takes the challenge statement as a hypothesis and uses no `sorry`. No sentence
of the Covers paragraph needs changing.

## Checklist (Erdos-specific audit checklist)

- **Quantifiers and scope.** Pass. The target and the Statement are both "for
  all": all $k$ (uniformity), all ground types, all families, with $C$ before
  them. The boundary cases are $n=0$, excluded by the Covers paragraph and
  necessarily so; $k\le2$, handled and checked; and uniformity $0$ in the
  target, where the hypothesis cannot hold, which leaves the target true and
  costs nothing because the Statement needs only $n\ge1$.
- **Circularity.** Pass. The derivation assumes the target and concludes the
  Statement; it assumes nothing equivalent to its conclusion. The target's own
  proof is outside this review.
- **Model and convention changes.** Pass. The Lean objects (finite sets of a
  type, `Finset.card`, subset, intersection under a classical decision of
  equality) were unfolded to their meaning above. The transfer from Lean
  families to families of sets in general is proved for finite families over
  any type of one level, and argued for infinite families and other ground
  sets.
- **Finite and statistical overreach.** Not applicable: the target is a
  universal statement. The two concrete checks (`hypothesis_satisfiable`,
  `triangle_no_sunflower`) only show that the target is not vacuous; they are
  not cited as coverage.
- **Uniformity.** Pass. $C$ depends on $r$ (the problem's $k$) alone, as the
  Statement allows $c_k$ to depend on $k$; it is uniform in the uniformity, the
  ground type and the family. The derivation would not go through if $C$
  depended on $n$.
- **Extremal conclusions.** Pass. $f(n,k)$ is a minimum. It was handled in its
  own terms: $f(n,k)<c^n$ was written as "some $m<c^n$ forces a sunflower",
  which is equivalent and avoids a default value for an empty infimum. No
  sharpness is claimed.
- **Consequences and composition.** Pass. Each "so" was checked on its own:
  "so $f(n,k)\le C^n+1<(C+2)^n$", "and $c_k=C+2$ answers the question", "so
  the theorem gives $f(n,k)\le C^n+1$ … and answers the Statement". The
  composition of the target with the trivial cases and the arithmetic is
  proved in Lean.
- **Computation.** Pass for the reviewer's own checks: exact Lean
  elaboration and kernel checking, no numerics. The subject's own counts are
  outside the verdict.
- **Reproduction.** Pass for the reviewer's checks: both files were compiled
  twice, once in scratch and once at their retained paths, with the same
  output. The subject's reproduction statements (module count, keyword search)
  are outside the verdict and were not rerun.
- **Source and verdict fidelity.** Pass for the target: the claim's
  characterization of the theorem matches the source statement in both copies.
  The characterization of the port ("only in the lines that the Lean module
  system needs") is outside the verdict and carries the observation above.

## Shared canonical failure modes and named patterns

- **"Almost all" upgraded to "all".** Not applicable: no density statement;
  both sides say "all".
- **Induction that presupposes termination.** Not applicable: no induction in
  the statements; the reviewer's derivation uses none.
- **Probabilistic or averaging heuristics as proofs.** Not applicable.
- **Circular use of a statement equivalent to the claim.** Not found; see
  Circularity above.
- **Exceptional sets dropped from density arguments.** Not applicable as a
  density matter. The exceptional case $n=0$ is stated, not dropped.
- **Finite verification cited as more than base-case coverage.** Not found.
- **Convergence of a relaxed or averaged system.** Not applicable.
- **Model-class transport instead of entailment.** Not applicable: no axiom
  system or certificate class is extended. The entailment from target to
  Statement is proved, not inferred from similar wording.
- **Uniformity asserted from finitely many instances.** Not found: the
  uniformity of $C$ is read from the quantifier order of the elaborated type.
- **Extremal claims in the claim's own units.** Pass; see Extremal
  conclusions.
- **Consequence sentences are claim surfaces.** Pass; each was attacked
  separately.
- **Carry hypotheses actually used.** Pass: $r\ge3$, exact uniformity and the
  strict size bound are carried; $n\ge1$ is carried by the Covers paragraph.
- **A composition inherits its unproved premises.** Pass within scope: the
  Covers composition consumes only the target and facts proved here. The
  target's proof is covered by the separate mechanical record.
- **Reproducibility notes are claims.** The subject's notes of this kind are
  outside the verdict. The reviewer's own rerun commands were run verbatim
  from the retained files.
- **Verifier quotations are claims.** Not applicable: the subject quotes no
  verifier's ruling.
- **Verdict words spelled in full.** Done.
- **Certified-bracket functions fail loudly.** Not applicable: no numerical
  routine.
- **A harness leg with no failing input is decoration.** Pass. Each check has
  an input on which it fails. The textual comparison of the two `pp.all`
  prints fails on any difference in a name, instance, binder or universe, and
  the expression comparison on any difference but binder annotations. In
  `problem20_of_challenge`, a base chosen after the uniformity would leave no
  $c$ to fix before $n$, and $c=C+1$ would leave a false goal at $n=1$, so
  neither variant can be proved. `fails_at_zero` is the failing input for the
  unrestricted reading of the Statement. `triangle_no_sunflower` shows that
  the target's conclusion can fail, and `hypothesis_satisfiable` that its
  hypothesis can hold.
- **A gate that reads caches instead of re-running.** Disclosed limit. The
  ported type was read from the tree's compiled module, since the rules forbid
  rebuilding. The source text of the statement was compared separately and is
  identical; that the compiled module comes from that source is for the
  separate mechanical record. The reviewer's own files were elaborated afresh
  on each run.

The two neighbouring disciplines: correlated samples do not arise; each check
was matched to its coverage above.

## Weakest steps

1. **Reading the Statement for $n\ge1$.** The Statement as printed does not
   restrict $n$. At $n=0$, $c^0=1$ forces $m=0$, and the empty family (at least
   $0$ members, no $k$-sunflower for $k\ge1$) defeats every $c$. So the literal
   unrestricted reading is false for trivial reasons and cannot be the
   question; the Covers paragraph's "for every $n\ge1$" is the reading the
   Statement needs. If a reader insisted on "for all sufficiently large $n$",
   the theorem gives more than is asked.
2. **From "more than $C^n$" to $f(n,k)<c_k^n$, all $k$.** For $k\ge3$: every
   family of at least $C^n+1$ members has more than $C^n$, so $C^n+1$ has the
   forcing property, hence $f(n,k)\le C^n+1$. For $n=j+1\ge1$ and $C\ge1$,
   $C^{j+1}+1<C^{j+1}+2C^j=C^j(C+2)\le(C+2)^{j+1}$. For $k\le2$: $m=k$ forces a
   sunflower, and $k\le2<3\le3^n$. Proved in Lean, axioms standard.
3. **The sunflower encoding and the ground set.** The target encodes $r$
   distinct members as a subfamily of card $r$; the Statement speaks of $k$
   distinct sets. The two encodings are proved equivalent. The target
   quantifies over types of one universe level, the Statement over arbitrary
   sets; a finite family relabels injectively into $\mathbb{N}$, preserving
   everything the statement mentions, and an infinite family contains a finite
   one of the needed size.

## Strongest attack

**The attack.** Show that the ported file's theorem is not the challenge's,
because its context gives a name or notation another meaning. The ported file
is a module with `@[expose] public section`, imports a large development, opens
two of its namespaces (which activates their scoped notations and scoped
instances), and sits in the namespace `OAI.Combinatorics.Sunflower`, where a
declaration such as `OAI.Finset` or `OAI.Combinatorics.Finset` from the
imported closure could capture the name `Finset`. A scoped or
global instance of `Inter`, `HPow ℕ ℕ ℕ`, `LT ℕ` or of the order on `Finset`
would change the statement while leaving its text unchanged. Separately, the
challenge file was written against the release's Mathlib, in which `⊆` on
`Finset` may have elaborated to `HasSubset.Subset` rather than `LE.le`.

**Why it failed.** The fully explicit print (`pp.all`: all implicit arguments,
instances, universes and full names) of the ported theorem's type is identical,
line for line, to the print of the challenge statement elaborated over Mathlib
alone. The ported type also equals, as a Lean expression, the challenge
statement elaborated in the root namespace of the ported environment, and both
carry the universe parameters `[u]`. Every constant in the print is a Mathlib
or core constant (`Finset`, `Finset.card`, `Finset.instInter`,
`Finset.instPartialOrder`, `SetLike.instMembership`, `Finset.instSetLike`,
`Monoid.toNPow`, `Nat.instMonoid`, `instLTNat`, `instLENat`,
`Classical.propDecidable`). On the Mathlib version: under either elaboration
`G ⊆ F` means $\forall x\in G,\ x\in F$ (`Finset.subset_iff`), so the meaning
does not depend on it.

**Other attacks, all failed.**

- *Vacuity.* The hypotheses can hold for every $C$ (`hypothesis_satisfiable`:
  $C+1$ singletons), and the conclusion can fail (`triangle_no_sunflower`: the
  three edges of a triangle form a $2$-uniform family of three members with no
  $3$-sunflower). So the target has content; with $r=3$ it forces $C\ge2$.
- *Default values.* No infimum, division, logarithm or empty product occurs in
  the target. The base case $C^0=1$ is the true value. The reviewer's own
  rendering of the Statement avoids the default $0$ of an empty infimum.
- *Quantifier order.* If $C$ were chosen after $k$, the statement would only
  say that $f(n,k)$ is finite (take $C$ with $C^n\ge f(n,k)$). The elaborated
  type puts `∃ C` outside `∀ k α F`, and the derivation depends on it.
- *Strictness.* "More than $C^k$ members" is the strict `C ^ k < F.card`, as
  the row says. The Covers paragraph's strict "$C^n+1<(C+2)^n$" holds for
  $n\ge1$; the base $C+1$, which the claim does not use, would make it an
  equality at $n=1$.
- *Distinctness.* A `Finset` of `Finset`s has distinct members, and a
  subfamily of card $r$ has $r$ distinct members; no multiset reading enters.

## Premises

- **Consumed corpus claims.** None. The Claim, Covers and Formalization
  paragraphs name no native corpus claim, and the reviewer found none consumed.
  The Formalization paragraph links a library card only to say where the port
  is vendored.
- **External interface.** `OAI.Combinatorics.Sunflower.erdosRadoSunflower`:
  its statement in `Challenge.lean` and in the ported
  `vendor/OAI/OAI/Combinatorics/Sunflower/FixedBase.lean`, read in full;
  reading depth "claims checked" (statement only; proof not read for
  soundness). `OAI.Combinatorics.Sunflower.fixedBase_words` in the same file:
  statement read, used only for the remark on Covers sentence 5; `WordFree` was
  not read.
- **Mathlib declarations relied on**, at the revision the tree pins, statements
  or definitions read:

  - `Mathlib/Data/Finset/Defs.lean`: `Finset`, `Finset.instSetLike`,
    `Finset.mem_def`, `Finset.instPartialOrder`, `Finset.subset_def`,
    `Finset.subset_iff`.
  - `Mathlib/Data/Finset/Card.lean`: `Finset.card`, `Finset.card_le_one`,
    `Finset.card_eq_two`, `Finset.exists_subset_card_eq`,
    `Finset.eq_of_subset_of_card_le`, `Finset.card_image_of_injective`,
    `Finset.card_range`, `Finset.card_singleton`.
  - `Mathlib/Data/Finset/Lattice/Basic.lean`: `Finset.instInter`,
    `Finset.mem_inter`, `Finset.inter_comm`.
  - `Mathlib/Data/Multiset/FinsetOps.lean`: `Multiset.ndinter`,
    `Multiset.mem_ndinter`.
  - `Mathlib/Tactic/SetNotationForOrder.lean`: module documentation (how `⊆`
    elaborates on `Finset`).
  - `Mathlib/Algebra/Group/Nat/Defs.lean`: `Nat.instMonoid` and its `npow`.
  - `Mathlib/Data/Fintype/EquivFin.lean`: `Finset.equivFinOfCardEq`.
  - `Mathlib/Data/Finset/Image.lean`: `Finset.image_subset_iff`.
  - `Mathlib/Data/Finset/Insert.lean`: `Finset.singleton_injective`.
- **Lean core declarations relied on**, statements or definitions read:

  - `Init/Classical.lean`: `Classical.propDecidable` (scoped, low priority).
  - `Init/Data/Nat/Basic.lean`: `Nat.mul_le_mul_right`, `Nat.pow_le_pow_left`.
  - `Init/Data/Nat/Lemmas.lean`: `Nat.le_self_pow`, `Nat.one_le_pow`.
  - `Lean/Expr.lean`: `Expr.eqv`, the `BEq Expr` instance (alpha equivalence,
    binder annotations ignored; the `pp.all` print shows the binders, which
    agree).

- **Explicit assumptions**, from the assignment and not under review:

  1. the supplied `Challenge.lean` is the challenge file of `openai/math` at
     commit `3344da59991ed94f9ba711217b29c1d760badfa6`;
  2. the ported file read is the file of `plasma-ai/erdos-535` at commit
     `f71f5b894d008b4ddafe13754b350b7fb3417692`.

- **Batch order.** Not a batch; none.

## Verdict and limitations

**Verdict: refutation-failed.** The Lean target, as `Challenge.lean` states it
and as the ported file states it, says what the row's two sentences say: the
same objects, quantifiers, hypotheses, conventions, constants, exceptional
cases and conclusion. The two copies are the same statement. Every asserting
sentence of the Covers paragraph survives attack, and the theorem answers the
question as the Statement poses it, in full, for $n\ge1$.

**A sentence the reviewer would change, for precision only.** The Formalization
paragraph's sentence

> The base is chosen before $k$ and the ground type, so the theorem gives
> $f(n,k)\le C^n+1$ for every $n$ and answers the Statement for $k\ge3$; it
> does not state the manuscript's bound on $\log B_r$, which the release's
> family page `lean/docs/379.md` lists as unformalized.

uses $k$ for the theorem's uniformity and for the problem's number of petals.
Replacement:

> The base is chosen before $k$ and the ground type, so, with the theorem's
> $(r,k)$ read as the problem's $(k,n)$, the theorem gives $f(n,k)\le C^n+1$
> for every $n$ and answers the Statement for $k\ge3$; it does not state the
> manuscript's bound on $\log B_r$, which the release's family page
> `lean/docs/379.md` lists as unformalized.

The verdict does not depend on this change.

**Limitations.**

- The proofs are not reviewed. The target's proof, and that the compiled
  module comes from the source read, are for the separate mechanical record.
- The challenge statement was elaborated against the tree's Mathlib, not the
  release's own pin. The meaning of every name it uses is the same under
  either; this is argued, not checked against the release's Mathlib.
- The release's own `FixedBase.lean`, its toolchain, its Comparator
  configuration, its family page and the rest of its modules were not given.
  The Formalization paragraph's statements about them, including the line
  range and the account of the port, are unchecked; see the observation on the
  ported file's third line.
- "Not formalized" in Covers sentence 5 is checked only against the target and
  the ported file.
- The reviewer does not know the license of the release's Lean. This report and
  `util/ChallengeMeaning.lean` quote the statement in full because the
  comparison needs it.

## Retained Lean checks

Both files are in
`library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity/util/`.
In the commands, `<tree>` is a built copy of `plasma-ai/erdos-535` at commit
`f71f5b894d008b4ddafe13754b350b7fb3417692` and `<util>` is that `util/`
folder. Neither file writes anything.

**`util/ChallengeMeaning.lean`** (imports Mathlib only). Part 1 copies the
challenge file verbatim, proof hole included, and prints its type with
`pp.all`. Part 2 defines the subfamily form of a sunflower (the target's),
an indexed form (an injective tuple), Problem 20 for $n\ge1$ with
$f(n,k)<c^n$ written as "some $m<c^n$ forces a sunflower", and the challenge
statement at universe level zero. It proves `subfamily_iff_indexed`,
`challengeStatement_holds` (the challenge theorem has that type),
`small_sunflower`, `problem20_of_challenge`, `fails_at_zero`,
`hypothesis_satisfiable` and `triangle_no_sunflower`, and prints their axioms.

```sh
nice -n 19 lake +leanprover/lean4:v4.35.0 -d <tree> env lean --root=<util> <util>/ChallengeMeaning.lean
```

It exits 0 and prints the `pp.all` block below, the warning
``ChallengeMeaning.lean:32:8: warning: declaration uses `sorry` `` (the copied
proof hole; the printed path is the file's absolute path), and:

```text
'Review.problem20_of_challenge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review.fails_at_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review.subfamily_iff_indexed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review.hypothesis_satisfiable' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review.triangle_no_sunflower' depends on axioms: [propext, Classical.choice, Quot.sound]
'Review.challengeStatement_holds' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

Only `challengeStatement_holds` uses the copied hole; it exists to show that
the hypothesis of `problem20_of_challenge` is the challenge theorem's type.

**`util/PortedStatement.lean`** (imports
`OAI.Combinatorics.Sunflower.FixedBase`). It prints the ported theorem's type
with `pp.all`, elaborates the challenge statement as `challengeCopy` in the
root namespace with only `open scoped Classical`, proved by the ported
theorem, and compares the two types as expressions.

```sh
nice -n 19 lake +leanprover/lean4:v4.35.0 -d <tree> env lean --root=<util> <util>/PortedStatement.lean
```

It exits 0 and prints the `pp.all` block below and:

```text
level params: [u] [u]
types structurally equal: true
```

**The `pp.all` block.** Both files print these 41 lines, identically (checked
with `diff` on the two outputs after removing the other lines):

```text
OAI.Combinatorics.Sunflower.erdosRadoSunflower.{u_1} : ∀ (r : Nat)
  (hr : @LE.le.{0} Nat instLENat (@OfNat.ofNat.{0} Nat (nat_lit 3) (instOfNatNat (nat_lit 3))) r),
  @Exists.{1} Nat fun (C : Nat) =>
    And (@LE.le.{0} Nat instLENat (@OfNat.ofNat.{0} Nat (nat_lit 1) (instOfNatNat (nat_lit 1))) C)
      (∀ (k : Nat) (α : Type u_1) (F : Finset.{u_1} (Finset.{u_1} α)),
        (∀ (A : Finset.{u_1} α),
            @Membership.mem.{u_1, u_1} (Finset.{u_1} α) (Finset.{u_1} (Finset.{u_1} α))
                (@SetLike.instMembership.{u_1, u_1} (Finset.{u_1} (Finset.{u_1} α)) (Finset.{u_1} α)
                  (@Finset.instSetLike.{u_1} (Finset.{u_1} α)))
                F A →
              @Eq.{1} Nat (@Finset.card.{u_1} α A) k) →
          @LT.lt.{0} Nat instLTNat
              (@HPow.hPow.{0, 0, 0} Nat Nat Nat
                (@instHPow.{0, 0} Nat Nat (@NPow.toPow.{0} Nat (@Monoid.toNPow.{0} Nat Nat.instMonoid))) C k)
              (@Finset.card.{u_1} (Finset.{u_1} α) F) →
            @Exists.{u_1 + 1} (Finset.{u_1} (Finset.{u_1} α)) fun (G : Finset.{u_1} (Finset.{u_1} α)) =>
              And
                (@LE.le.{u_1} (Finset.{u_1} (Finset.{u_1} α))
                  (@Preorder.toLE.{u_1} (Finset.{u_1} (Finset.{u_1} α))
                    (@PartialOrder.toPreorder.{u_1} (Finset.{u_1} (Finset.{u_1} α))
                      (@Finset.instPartialOrder.{u_1} (Finset.{u_1} α))))
                  G F)
                (And (@Eq.{1} Nat (@Finset.card.{u_1} (Finset.{u_1} α) G) r)
                  (@Exists.{u_1 + 1} (Finset.{u_1} α) fun (K : Finset.{u_1} α) =>
                    ∀ (A : Finset.{u_1} α),
                      @Membership.mem.{u_1, u_1} (Finset.{u_1} α) (Finset.{u_1} (Finset.{u_1} α))
                          (@SetLike.instMembership.{u_1, u_1} (Finset.{u_1} (Finset.{u_1} α)) (Finset.{u_1} α)
                            (@Finset.instSetLike.{u_1} (Finset.{u_1} α)))
                          G A →
                        ∀ (B : Finset.{u_1} α),
                          @Membership.mem.{u_1, u_1} (Finset.{u_1} α) (Finset.{u_1} (Finset.{u_1} α))
                              (@SetLike.instMembership.{u_1, u_1} (Finset.{u_1} (Finset.{u_1} α)) (Finset.{u_1} α)
                                (@Finset.instSetLike.{u_1} (Finset.{u_1} α)))
                              G B →
                            @Ne.{u_1 + 1} (Finset.{u_1} α) A B →
                              @Eq.{u_1 + 1} (Finset.{u_1} α)
                                (@Inter.inter.{u_1} (Finset.{u_1} α)
                                  (@Finset.instInter.{u_1} α fun (a b : α) =>
                                    Classical.propDecidable (@Eq.{u_1 + 1} α a b))
                                  A B)
                                K)))
```

`#check @…` names the universe `u_1` in both prints; the declarations' own
universe parameter is `u` in both, as the second file's output shows.
