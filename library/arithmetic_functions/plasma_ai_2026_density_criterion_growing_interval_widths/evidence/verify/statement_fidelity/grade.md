---
name: arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/grade
title: "Grade: statement-fidelity review of the Problem 122 targets"
desc: |
  Pass for the statement-fidelity report on the eight Problem 122 targets,
  with the verdict refutation-failed accepted; one optional rewording of a
  Covers sentence is given, and the verdict holds with or without it.
created: 2026-12-03T00:08:46Z
updated: 2026-12-03T00:08:46Z
---

# Grade: statement-fidelity review of the Problem 122 targets

***

## Subject and independence

**Grader.** An independent grader: a Claude Opus 5.5 model instance in a fresh
context, given only its grading task. It took no part in writing the report,
the assignment, the claim page, the problem page or the Lean development, did
not prepare the subject, and has not seen the context in which any of them was
written. It is distinct from the reviewer and from the authors. It contacted no
one, used no network and made no web search.

**Date of examination.** 2026-12-03 (UTC).

**Paths.** In this record `<card>` stands for

`library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths`

and "the report's folder" for `<card>/evidence/verify/statement_fidelity/`.

**Graded.**

- The report: `<card>/evidence/verify/statement_fidelity/review.md`.
- Its support files, in the report's folder: `util/PrintChallenge.lean`,
  `util/PrintSolution.lean`, `util/Readings.lean`.
- The assignment it answers:
  `<card>/evidence/assets/statement_fidelity/assignment.md`.

**Reviewed subject.** Frozen 2026-12-02T23:27:33Z:
`<card>/evidence/assets/statement_fidelity/mathematical_subject.md` and
`<card>/evidence/assets/statement_fidelity/Challenge.lean`.

**External source.** The public repository `plasma-ai/erdos-122` at commit
`42262e6487c1194663435bba37e844311d397395`, on Lean and Mathlib `v4.35.0-rc4`,
read in an extracted, built copy.

**What the grader read.** The grading task; the report, its three support
files, the assignment and the two subject files, in full; at the corpus state
of the freeze time, `docs/verification.md` in full, and `docs/anatomy.md` and
`docs/lean_authoring.md`, whose named sections were read (each command prints
the whole page); for the subject check only, the two pages that the subject's
headings name, at the same state, in full; in the external tree,
`Challenge.lean`, `Solution.lean`, `Erdos122/Statement.lean` and
`Erdos122/FinalAssembly.lean`, in full. In Mathlib (paths relative to its
package folder), at their definitions: `Mathlib/Data/Nat/Totient.lean`
(`Nat.totient`), `Mathlib/Data/Nat/PrimeFin.lean` (`Nat.primeFactors`),
`Mathlib/Data/Nat/Factors.lean` (`Nat.primeFactorsList`),
`Mathlib/NumberTheory/Divisors.lean` (`Nat.divisors`),
`Mathlib/NumberTheory/ArithmeticFunction/Misc.lean`
(`ArithmeticFunction.sigma`, `ArithmeticFunction.cardFactors`),
`Mathlib/Algebra/Order/Floor/Defs.lean` (`FloorSemiring`, `Nat.ceil`),
`Mathlib/Order/Monotone/Defs.lean` (`Monotone`); located only:
`Mathlib/Basic/Real/Basic.lean` (`Real`, `Real.decidableLT`),
`Mathlib/Basic/FunLike/Basic.lean`; statements only:
`Mathlib/Data/Set/Operations.lean` (`Set.mem_ofPred`),
`Mathlib/Data/Finset/Card.lean` (`Finset.card_union_le`). In Lean's core
source (relative to its root): `Lean/MonadEnv.lean` (`Lean.findModuleOf?`);
`Init/Data/Nat/Coprime.lean` located only. One file of the external tree
outside the read set reached the grader; see "Independence and exposure
ruling".

**Grader's own Lean file.** `util/grader_checks.lean` in the report's folder,
described under "The grader's own finding".

## The assignment

The seven items of "Independence and the assignment":

1. Refutation charge: section 1. It charges refutation and names the attack
   surfaces: weaker, stronger or different targets, Lean and Mathlib
   conventions, vacuous hypotheses, a statement module that redefines a name,
   and the Covers paragraph's reach.
2. Claim, convention and consumed rows: section 2. The claim is the Claim and
   Covers paragraphs of the subject; a table maps each part to its target; no
   convention is added; consumed rows: none. The Claim and Covers paragraphs
   link only to the problem page and name no native claim, so "none" is the
   list the frozen bytes give.
3. Exact subject: section 3. Repository-relative paths, the freeze time, the
   external repository and commit, the read set and the exclusions. The
   assignment names the corpus revision by its freeze time only; the reviewer
   read the rule pages at that revision, so its operating instructions
   supplied it, which keeps commit ids out of the tracked record.
4. Complete contract and checklist: section 4. A script compared sections 4.1
   to 4.4 line by line with "Report contract — void if any part is missing",
   "Audit checklist — the canonical failure modes" and the Erdos-specific
   "Whole-claim report" and "Audit checklist" of `docs/verification.md` at the
   freeze state: each is the whole section and identical. Section 4.5 is the
   first paragraph of `docs/lean_authoring.md` "Statement fidelity and
   validation", as it says, and identical. Section 4.6 copies the two verdict
   passages of "Grading and claim standing" and the verdict paragraph of
   "Durable reports and current standing", identical; its last paragraph,
   which gives the three verdict words their meaning for a statement-fidelity
   review, is the assignment's own text and says so ("Here the words mean
   this").
5. Durable home: section 5, with instructions to keep reasoning and code.
6. Dependency standing: section 6; none applies.
7. Batch and second cycle: section 7; neither applies.

**Exclusions.** The assignment supplies no private plans, memory, motivating
narrative, sibling verdict or unrelated approach. Its question section says
that `Solution.lean` proves the eight theorems and that a mechanical record
covers the build and the kernel. These say that proofs exist; they say nothing
about whether the statements match the claim and do not steer toward
agreement. The module documentation of `Challenge.lean` carries the authors'
own explanations of their definitions and a novelty sentence; it is part of
the frozen external file and cannot be cut from it.

**Neutrality.** The descriptions of the subject are neutral. The instructions
in section 2 ("Decide whether that unfolding is the negation of the Lean
definition", "decide whether the reading it describes is the reading the Lean
definitions fix") are open questions.

**Facts stated about the subject.** Each one checked is right:
`Challenge.lean` imports Mathlib alone and states eight theorems; it is byte
for byte the tree's `Challenge.lean` (`cmp`); the subject is the pages' text
unchanged (next section); the rule pages' other sections hold no text about
the subject (search of the three pages for the problem number and for
"clust": no hit); no native claim is consumed. Two statements are not
verifiable from the subject alone. "The claim page says that these eight
theorems are its claim" is a paraphrase: the subject's Claim and Covers
paragraphs name no Lean declaration. The claim page's "Argument and
formalization" paragraph, outside the subject, names exactly these eight
declarations as what the separate project supplies, and its "Depends on"
paragraph says that the claim rests on their checked proof terms; the
paraphrase is accurate. The Mathlib revision is not checkable from the read
set; it falls under the assignment's explicit assumption that the supplied
files are the external repository's at its commit. Nothing the assignment
states as fact about the subject is wrong.

## The subject

A script compared `mathematical_subject.md` with the two pages at the freeze
state. Its first section, headed
`wiki/problems/arithmetic_functions/E0122/_index.md`, is that page's
Statement, modified Statement and Notes paragraphs, 34 lines, identical. Its
second section, headed
`wiki/problems/arithmetic_functions/E0122/claims/2026_12_01_plasma_ai.md`, is
that page's Claim paragraph, closing convention and Covers paragraph, 41
lines, identical. The file adds only a title, a "Frozen" line and the two
headings. `Challenge.lean` in the subject is byte for byte the external
tree's `Challenge.lean` (`cmp`).

**Left out of the problem page.** Front matter (status, claim value, tags);
title and navigation links; the Status paragraph; Source; References; the
Formalization paragraph; the Current assessment section; the generated list of
linked library material. Status, front matter and Current assessment are
standing and must not travel. Source and References are bibliographic; the
Notes cite [Er97] and [Er97e] by key, and no finding turns on the full
reference. The Formalization paragraph describes the external development in
terms the assignment already gives. None of it carries a statement the review
needed.

**Left out of the claim page.** Front matter (title, description, authors,
status, claim value, scope, dates, links); "Who proved what" (attribution, not
under review); "Argument and formalization"; "Standing" (must not travel);
"Depends on". Two of these carry statements about the subject. "Argument and
formalization" is the page's own list of its Lean targets; it also says where
the checking status is recorded, so cutting it whole is defensible, and its
eight names are exactly the assignment's table. "Depends on" says the claim
rests on no page of this wiki and that the earlier $\omega$ construction is
its origin, not a premise; that confirms "Consumed ledger rows: none". The
review did not need either beyond what the assignment supplied (see
"Assignment defects", item 3).

**Kept material.** Nothing kept is material a reviewer should not have had.
The Notes are formulation notes. The Covers sentence "this page records the
claim as partial, so the problem's standing stays open" reports the claim's
scope and the problem's derived standing; it belongs to the paragraph the
review must judge sentence by sentence, and it carries no verification
standing, review result or tier.

**Grader's exposure.** Reading the two pages in full exposed the grader to
their standing text: the claim's status, a build and replay receipt, a note
that the statement review is not filed, the problem's standing, and the
standing of another claim. None of it is used in the grader's own finding.

## Assignment defects

The report names no assignment defect. Two of its limitations bear on the
assignment, and three further points needed a ruling.

1. *The subject could not be compared with the corpus at the freeze time.*
   Not a defect: the reviewer reads the supplied extraction and never extracts
   from the repository; the comparison is the grader's. Made above: identical.
   The reviewer's handling (stating the limit, tying `Challenge.lean` to the
   external source by `cmp`) was sound. The verdict is supported.
2. *What Erdős reported was outside the read set.* Not a defect. The only
   claim surface that mentions it is the Covers scope sentence, whose
   compatibility clause is a logical claim. The subject describes the report
   enough to judge it: the Notes say that [Er97] has the width tend to
   infinity faster than the normal order of $f$, and the module documentation
   of `Challenge.lean` describes reported intervals with growing normalized
   counts and widths above the normal-order scale. The problem page's further
   discussion sits in its Status and Current assessment, which must not
   travel. The reviewer checked the clause as logic and stated the limit;
   sound. The verdict is supported.
3. *The subject does not tie the claim to the eight declarations.* The Claim
   and Covers paragraphs name no Lean declaration; the tie comes from the
   assignment's question section and table. Not a defect needing repair: the
   page's own list, cut with a paragraph that also points at checking status,
   names exactly the table's eight declarations. The report should have said
   that the tie came from the assignment; instead its "Source and verdict
   fidelity" item quotes the assignment's paraphrase as the claim's own
   description. Immaterial; the verdict is supported.
4. *The proof term of `width_classification` lies outside the read set.* In
   `Solution.lean` it is `width_classification_proved`, which
   `Erdos122/FinalAssembly.lean` does not declare; it comes from a module that
   file imports. Not a defect: fidelity concerns the statement
   `Solution.lean` writes, which the kernel checks against the proof term, and
   that statement was compared. The report misdescribes the location
   ("Disagreements with the report", item 1).
5. *The Mathlib revision cannot be read from the read set.* Not a defect: it
   is covered by the assignment's explicit assumption and by the separate
   mechanical record.

No consumed row was omitted.

## Contract, part by part

- **Subject block.** Present and complete: role and independence facts with
  the model disclosed, the date of examination, the two subject paths and the
  freeze time, the claim scope and convention, the external source as section
  3.2 names it, the independent checks with their location, a rerun command
  and what they printed. The rerun command uses placeholders for the tree and
  the folder; the record rules bar machine paths, so this is the concrete form
  available.
- **Independence section.** Present: separation from authorship, allowed and
  actual reading with Lean and Mathlib paths, the state of the frozen subject
  and its limit, and the exposures.
- **Restatement.** Present. Every definition is unfolded to imported names
  (`Nat.ceil` through `gc_ceil`, `Finset.Icc`, `Finset.range`,
  `Finset.filter`, `Finset.card`, `Nat.cast`, the five functions down to
  `Nat.primeFactorsList`, `Nat.Coprime` and `Nat.divisors`), and each target
  is stated in ordinary words before the comparison. Facts F1 to F7 carry the
  comparison.
- **Checklist.** Present: all ten Erdos items with verdicts and reasons for
  inapplicability; all seven shared canonical modes; all twelve named
  patterns. The two neighbouring disciplines are covered where they apply
  (correlated samples under the Erdos statistical item; coverage by matching
  each check to what it shows).
- **Weakest steps.** Present: three steps (`hits` against $Q_f$, item 2's
  unfolding, the domain and width conventions), each rederived and tied to
  where it composes.
- **Strongest attack.** Present: the growth sentence of Covers, with the
  witness pair and the reading under which it would fail; five further
  attacks listed with the reason each failed.
- **Premises.** Present: no consumed claim, the external interfaces and
  reading depth, the Mathlib and core reading, the two explicit assumptions,
  no batch. One inaccuracy (item 4 above).
- **Findings on the claim table.** Present for all nine rows.
- **Findings on the Covers paragraph.** Present for all five asserting
  sentences.
- **Verdict and limitations.** Present, the verdict word in full, one
  replacement proposed, five limitations.
- **Independent code.** Three retained files. The grader reran each with the
  stated command: `util/PrintChallenge.lean` and `util/PrintSolution.lean`
  each exit 0 and print 158 lines, byte-identical; `util/Readings.lean` exits
  0 with no output. The report's reproducibility statements hold.

Every part of the contract is present and does what the contract asks.

## Independence and exposure ruling

The reviewer qualifies: fresh context, isolation, model disclosed, no part in
the subject. Its disclosed exposures, by the content test:

- *Two general agent-instruction files placed in its context, the
  organization-wide one and the corpus repository's root file.* They hold
  general repository, workflow and writing rules and no text about Problem
  122, its claim, the external development or any review. Nothing in the
  report could only have come from them. The direction of the strongest attack
  follows from the Covers sentence itself, and the strength of the charge
  follows the assignment. Immaterial.
- *The operating instructions name the build folder as one of four
  formalizations prepared that day.* No content about the others. Immaterial.

The report also lists Mathlib lemmas read only for its own checks
(`Nat.sInf_mem`, `Finset.card_le_card` and others). Mathlib holds nothing
about the subject; immaterial. Each specific in the report (Comparator,
`BadWidth`, [Er97], `width_classification_proved`) traces to an allowed file.
The reviewer's independence stands, and every disclosed exposure is
immaterial.

The grader's own exposures: the same two agent-instruction files reached its
context unrequested (the corpus file when it first read a file in the corpus
tree), with no text about the subject; the full text of the two pages read for
the subject check (above); and the external tree's `lean-toolchain` file,
outside the grader's read set, printed once while sizing the files. That file
is one line naming the Lean toolchain, `v4.35.0-rc4`, and holds nothing about
the subject. None of these is used in the grader's finding.

## The grader's own finding

**Definitions.** For $f:\mathbb N\to\mathbb R$:
`hits f x h` counts the $n$ with $1\le n\le\lceil x+h\rceil_+$ and
$x<n+f(n)<x+h$, where $\lceil y\rceil_+$ is the least natural $c$ with
$y\le c$ (`gc_ceil` of `FloorSemiring`). If $f(n)\ge0$ for $n\ge1$, a hit has
$n<x+h\le\lceil x+h\rceil_+$, so `hits` is $Q_f$; the reviewer's
`hits_eq_ncard` proves this, and its witness with $f(5)=-4.5$ shows the
hypothesis is needed (checked by hand). `DensityZero S` says that for each $k$
eventually $k\cdot\#(S\cap[0,n))\le n$, which is $\#(S\cap[0,n))=o(n)$.
`Admissible f F` is positivity on $(0,\infty)$, $F\ge L$ on a real tail for
each natural $L$, and one set $S$ with `DensityZero S` such that for each
natural $m$, eventually $mF(u)\le f(u)$ at integers $u\notin S$. `Clustering`
is: for each admissible $F$ and naturals $C,N$, some real $x\ge N$ has
$C\,F(x)<$ `hits f x (F x)`. `obstructions f C L m` is the set of naturals $u$
at which every natural $w\ge L$ with $mw\le f(u)$ has $Cw<$ `hits f u w`.
`Criterion` asks, for each natural $C\ge2$, naturals $L,m\ge1$ with the
obstruction set not of density zero. At the source: `Nat.totient n` counts
$a<n$ coprime to $n$; `Nat.primeFactors n` is the finset of
`Nat.primeFactorsList n`, which is empty at $0$ and $1$;
`ArithmeticFunction.cardFactors n` is that list's length;
`ArithmeticFunction.sigma 1 n` sums $d^1$ over `Nat.divisors n`, which is the
$d\in[1,n]$ dividing $n$. These are $\omega,\Omega,\phi,\sigma,\tau$ at
$n\ge1$ and $0$ at $n=0$. `Monotone` is "nondecreasing". The report's account
of each definition it cites is right.

**Rows.**

- *Definitions.* `hits` is $Q_f$ for every $f$ the claim allows; open interval,
  each index once. `Admissible` has the claim's three clauses and the claim's
  quantifier order ($\exists S$ before $\forall m$); its extra case $m=0$ asks
  $0\le f(u)$, true for the claim's $f$. `Clustering` has the claim's
  quantifiers with the strict inequality; natural $C,N$ give the same property
  as real ones because $F>0$ at $x\ge1$ (the reviewer's `not_clustering_iff`).
  `DensityZero` is the closing sentence's convention. Faithful.
- *Item 1.* `width_classification` assumes $f(n)\ge0$ for $n\ge1$ and states
  `Clustering f ↔ Criterion f`. In `Criterion`, natural $C\ge2$ are the
  integers $C\ge2$; $L,m\ge1$ follow $C$; for $m\ge1$, $mw\le f(u)$ is
  $w\le f(u)/m$; the comparison $Cw<$ `hits` is $Q_f(u,w)>Cw$; a start with no
  $w$ in range belongs to the set vacuously, which is the closing sentence;
  the start $0$, which the claim's set lacks, does not change density zero.
  Faithful.
- *Item 2.* Each of the five targets is `¬ Clustering` of the named function,
  which asserts an admissible width and natural $C,N$ with
  $Q_f(x,F(x))\le C\,F(x)$ on the real tail $x\ge N$: the claim's unfolding.
  Faithful, and not vacuous.
- *Item 3.* `exists_clustering_below`: `Monotone B` and "each natural $L$ is
  eventually at most $B$" are the hypotheses; the conclusion gives
  $f:\mathbb N\to\mathbb N$, positive everywhere (at $0$ as well, a harmless
  strengthening), tending to infinity, eventually at most $B$, and
  `Clustering`. The clustering conclusion has content: the reviewer's width
  $\sqrt{g(\lfloor x\rfloor_+)}$, with $g$ the running minimum, is admissible
  with $S=\emptyset$ (checked). Faithful.
- *Item 4.* `monotone_not_clustering` asks monotonicity on all of
  $\mathbb N$, positivity at $n\ge1$ and divergence. A claim function on the
  positive integers extends by $f(0)=0$, and $f(0)$ changes no definition.
  Faithful.
- *`Solution.lean` against `Challenge.lean`.* `Erdos122/Statement.lean`
  repeats the six definitions and `Solution.lean` the eight headers; the
  `pp.all` printouts, rerun by the grader, are byte-identical; and the
  grader's check A1 below shows that each name in them denotes the same
  declaration in both environments. Faithful.

**Covers paragraph.**

1. The reading sentence: true. `Admissible` requires $F\to\infty$; starts are
   real; one exceptional set serves every $m$; `Clustering` is unbounded on
   every tail. Checks A3 and A4 below show that neither reading choice narrows
   the property.
2. The items sentence: its first two clauses are true. Its third clause is
   true in the readings items 3 and 4 support, and imprecise; ruled under
   "Rulings on the report's findings and limits".
3. The description and standing sentence: outside the review by the
   assignment's section 2. As far as it concerns the targets, "the criterion
   is one" holds in the sense that `width_classification` is an equivalence
   for every nonnegative $f$.
4. The scope sentence: true. No target concerns the erdosproblems.com wording,
   monotone widths or Erdős's intervals. The compatibility clause holds as
   logic: one admissible width with bounded ratios contradicts only
   clustering, and a report of large counts at some intervals, at widths above
   the normal order, is not clustering.
5. The vacuous sentence: true. Check A2 below extends it.

**Attacks of the grader's own.**

- *A1. Same names, different declarations.* The `pp.all` comparison shows that
  both files use the same full names; it does not by itself show that a name
  such as `Nat.totient` denotes the same declaration in the environment of
  `Solution.lean`, whose import closure includes modules outside the read set.
  The grader's file imports `Solution` together with the five Mathlib modules
  that `Challenge.lean` imports. Lean refuses an import that brings two
  declarations of one name, so the file compiles only if no module in the
  closure of `Solution` declares a different constant under a name those five
  modules' closure declares. It compiles. Its `#eval` lists the 58 constants
  outside `Erdos122` that the six definitions (types and bodies) and the eight
  targets (types) use, as `Solution` states them, each with its declaring
  module: 22 in Lean core modules (`Init.Prelude`, `Init.Core`,
  `Init.Classical`, `Init.Data.Cast`, `Init.Data.Zero`) and 36 in modules of
  the pinned Mathlib folder (among them `Mathlib.Data.Nat.Totient`,
  `Mathlib.Data.Nat.PrimeFin`, `Mathlib.NumberTheory.Divisors`,
  `Mathlib.NumberTheory.ArithmeticFunction.Misc`,
  `Mathlib.Algebra.Order.Floor.Defs`, `Mathlib.Order.Monotone.Defs`,
  `Mathlib.Basic.Real.Basic`). The attack fails.
- *A2. The vacuous class.* If $f\le M$ on a set that does not have density
  zero, no width is admissible (clause (ii) makes $F>M$ at large integers, so
  clause (iii) with $m=1$ puts every large start of that set into $S$), so $f$
  clusters vacuously; and `Criterion` holds with $L=\lceil M\rceil_++1$,
  $m=1$, since those starts have no $w$ in range. So width_classification's
  two sides agree on this whole class, which is wider than the bounded
  functions. It also shows that the closing convention is load-bearing: for
  $f\equiv0$, without it the obstruction sets would be empty and item 1 would
  fail. The attack fails; Covers sentence 5 and the closing sentence are
  confirmed.
- *A3. One exceptional set or one per accuracy.* Reading "almost all" with a
  separate density-zero set $S_m$ for each $m$ gives the same admissible
  widths. Put $S'_m=S_1\cup\dots\cup S_m$, choose $T_1<T_2<\cdots$ with
  $\#(S'_m\cap[0,n))\le n/m$ for $n\ge T_m$, and let $S$ be the union of the
  $S'_m\cap[T_m,T_{m+1})$. For $n\in[T_j,T_{j+1})$,
  $S\cap[0,n)\subseteq S'_j\cap[0,n)$, so $S$ has density zero; and a
  $u\notin S$ with $u\ge T_m$ lies outside $S_m$. The Covers reading is not a
  narrowing.
- *A4. "Infinitely many $x$" over the reals.* Unbounded ratios over all
  positive real starts, with starts allowed to accumulate at a finite point,
  give the same property as unbounded on every tail. A width that bounds the
  ratio by $C$ on $[N,\infty)$ stays admissible when raised to $\max(F,1)$ on
  $(0,N)$, and then $Q_f(x,F(x))\le x+F(x)$ bounds the ratio by $1+N$ there.
  Not a narrowing.

The report's other attacks were checked and fail as it says: name capture
(A1 closes it fully), degenerate admissibility (it is the claim's own
definition), vacuous targets, coercions and order, and the density convention.
Its harness example for $f\equiv1$ (width $1/u$ at integers, $x+1$ elsewhere,
ratio below $2$) is right.

**Grader's Lean file.** Path:
`<card>/evidence/verify/statement_fidelity/util/grader_checks.lean`. It
imports `Solution` and the five Mathlib modules of `Challenge.lean`, runs the
`#eval` of A1, and proves `densityZero_of_subset`,
`not_admissible_of_small_on_dense`, `clustering_of_small_on_dense` and
`criterion_of_small_on_dense` (A2). Command, run under `nice -n 19`, where
`<tree>` is the built copy of the external source:

```
lake +leanprover/lean4:v4.35.0-rc4 -d <tree> env lean <card>/evidence/verify/statement_fidelity/util/grader_checks.lean
```

It exits 0 and prints 59 lines: `58 constants`, then one line per constant
giving its name and declaring module; no warning, no error, no `sorry`.

**Finding.** Each of the eight targets, with the six definitions, states its
row of the claim faithfully, and each asserting sentence of the Covers
paragraph is true of the targets; one is imprecise.

## Rulings on the report's findings and limits

- *Row findings (nine rows, all faithful).* Upheld, each.
- *Definitions finding, with F1 to F6.* Upheld. F5's bound
  $Q_f(x,H)\le x+H$ for $f\ge0$ and its conclusion are right.
- *F7 (`Solution.lean` states what `Challenge.lean` writes).* Upheld; its
  argument is completed by A1.
- *Item 3 and item 4 non-vacuity.* Upheld.
- *Covers 1 accurate.* Upheld.
- *Covers 2: first two clauses accurate; the growth clause survives but is
  imprecise.* Upheld. The sentence as it stands is not false: in the reading
  "how fast $f$ tends to infinity" the pair from items 3 and 4 shows it
  (`same_divergence_rate`), and in the reading "a bound on growth" it is
  direct, since below every nondecreasing bound item 3 gives a clustering
  function and that function's running minimum does not cluster. It is
  imprecise, because in the reading "order of magnitude" ($f\asymp g$) items 3
  and 4 give no such pair, and a reader may take that reading. A change is
  optional and recommended, not required. The grader accepts the report's
  replacement word for word; it is true of the targets. The retained Lean
  proves the pair below the bound $B(n)=n$; the same argument, word for word,
  gives it below any bound. The verdict holds for the page with the sentence
  as it stands and with the replacement made (exact texts under "Grade").
- *Covers 3 not under review.* Upheld; the assignment's section 2 excludes
  it.
- *Covers 4 accurate, with the remark that items 2 and 4 also give failure
  under the erdosproblems.com wording in the same reading.* Upheld; every
  admissible width is a width that wording allows, and the sentence claims
  nothing there.
- *Covers 5 accurate.* Upheld; extended by A2.
- *Checklist verdicts.* Upheld, except the "Source and verdict fidelity"
  item's attribution ("Disagreements with the report", item 2).
- *Verdict refutation-failed.* Upheld.
- *Limitation: proofs not reviewed.* Correct scope.
- *Limitation: the `pp.all` comparison trusts the built files.* Accepted. The
  textual comparisons stand without them, and the built files are the
  mechanical record's subject. The grader's A1 rests on the same files.
- *Limitation: Covers sentence 3 and the recorded scope are outside the
  subject.* Correct.
- *Limitation: Erdős's intervals not read.* Accepted ("Assignment defects",
  item 2).
- *Limitation: the subject not compared with the freeze state.* Resolved by
  the grader's comparison: identical.

## Disagreements with the report

1. Premises says that the proof terms in `Solution.lean` are names of theorems
   in `Erdos122/FinalAssembly.lean`, which states the targets' statements.
   `width_classification_proved` is not declared in that file. Immaterial:
   the comparison rests on the statements `Solution.lean` writes.
2. The "Source and verdict fidelity" item quotes "these eight theorems are its
   claim" as the claim's description of the targets. That phrase is the
   assignment's; the subject's Claim and Covers paragraphs name no Lean
   declaration. Immaterial: the claim page's own list, outside the subject,
   names exactly these eight.
3. F7 concludes that every name in the targets resolves to the same constants
   in both environments, from the identity of the `pp.all` printouts alone.
   Identical full names do not exclude a same-named declaration from an
   unread module. The conclusion is right; A1 supplies the missing step.

The grader agrees with every finding and the verdict.

## Grade

**Pass.** The assignment meets its seven items and the exclusions, and its
copies of the rules are complete and unchanged. The subject is its pages' text
unchanged. The report meets every part of the contract, and its independence
stands with each exposure ruled immaterial. No assignment defect leaves the
verdict unsupported.

**Verdict accepted: refutation-failed**, in the meaning of the assignment's
section 4.6: every target states its part of the claim faithfully, and the
Covers paragraph survives the attacks.

**Optional change to the claim page.** The grade does not require a change.
If the page takes one, in the Covers paragraph of
`wiki/problems/arithmetic_functions/E0122/claims/2026_12_01_plasma_ai.md`,
replace the sentence

> In that reading item 1 characterizes the nonnegative $f$ with the property,
> item 2 says that the five named functions do not have it, and items 3 and 4
> show that the property is not decided by the rate of growth of $f$ alone.

with

> In that reading item 1 characterizes the nonnegative $f$ with the property,
> item 2 says that the five named functions do not have it, and items 3 and 4
> show that the property is not decided by how fast $f$ tends to infinity:
> below every nondecreasing bound that tends to infinity, item 3 gives an $f$
> with the property, and by item 4 its running minimum $\min_{k\ge n}f(k)$,
> which is nondecreasing and for every $L$ is at least $L$ from the same index
> on as $f$, does not have it.

The verdict refutation-failed holds for the page with the sentence as it
stands, and it holds once this change is made word for word.

## Accepted judgment

The grade accepts that the eight Lean targets of `Challenge.lean`, with its
six definitions, state what the claim's Claim paragraph says: its definitions
of $Q_f$, admissible width, clustering and natural density zero, and its four
items, row by row. It accepts that `Solution.lean` states the same
propositions, built from the same declarations. It accepts that each asserting
sentence of the Covers paragraph is true of the targets, with the growth
clause imprecise but not false, and with the description and standing
sentence judged only as far as it concerns the targets.

It does not say that the proofs are correct; that is the mechanical record's
subject. It does not say that the result is new or whose it is. It accepts no
written proof. It asserts no numerical tier. It does not judge whether the
modified Statement, or the reading the claim fixes, is the right statement of
Problem 122, whether a criterion of this kind answers the question, the scope
value the claim page records, or what Erdős reported.
