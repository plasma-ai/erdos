---
name: ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/grade
title: "Grade: statement-fidelity review of the Problem 561 target"
desc: |
  Pass for the statement-fidelity report on the Problem 561 target, with the
  verdict refutation-failed accepted, the scope found full and no change to
  a page required; five points about the assignment are resolved.
created: 2026-12-04T04:56:36Z
updated: 2026-12-04T04:56:36Z
---

# Grade: statement-fidelity review of the Problem 561 target

***

## Subject and independence

**Grader.** A fresh-context grader commissioned for this one grading; model
Claude Opus 5.5, the model the reviewer also discloses, in a separate context.
I took no part in writing the report, the claim page, the problem page, the
library card or its result page, or the Lean development, and I did not
prepare the assignment or the subject. I worked from the grading task alone,
which named what I may read. I had no contact with the author, the preparer or
the reviewer. I am distinct from the author and from the reviewer.

**Date of examination.** 2026-12-04 (UTC). All reading, compiling and writing
for this grade took place on that day.

**What was graded.** The report and its support file,

- `library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/review.md`
- `library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/util/FidelityChecks.lean`

and the assignment it answers,
`library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/assets/statement_fidelity/assignment.md`.

**Reviewed subject.** The two files below, frozen at 2026-12-04T04:19:53Z:

- `library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/assets/statement_fidelity/mathematical_subject.md`
- `library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/assets/statement_fidelity/Challenge.lean`

**External source.** The public repository `rleshner/erdos-561` at commit
`e295aeb88d59b15a0eeb2036712ea7d074a001fc`, on Lean and Mathlib `v4.33.1`,
read as the extracted, built copy the rebuild supplied. Lean paths below are
relative to that tree, to the Mathlib source root `.lake/packages/mathlib/`,
or to Lean's source root, as each item says.

**Material read.**

- The grading task; the report, its support file, the assignment and the two
  subject files, each in full.
- At the corpus commit of 2026-12-04T04:19:53Z: `docs/verification.md` in
  full; `docs/anatomy.md`, sections "Tiers" and "Problems and claims";
  `docs/lean_authoring.md`, sections "Statement fidelity and data discipline"
  and "Statement fidelity and validation". To find those sections I printed
  the heading lines of the last two pages and read no other section.
- For the subject check only, at the same commit and in full:
  `wiki/problems/ramsey_theory/E0561/_index.md`,
  `wiki/problems/ramsey_theory/E0561/claims/2026_12_03_leshner.md` and
  `library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/erdos_561.md`.
- External tree: `Challenge.lean`, `Solution.lean`, `Erdos561.lean`,
  `.lake/packages/formal_conjectures/FormalConjecturesForMathlib/Combinatorics/SimpleGraph/SizeRamsey.lean`
  and
  `.lake/packages/formal_conjectures/FormalConjectures/ErdosProblems/561.lean`,
  each in full. `Erdos561.lean` shows the proof of `erdos_561` and of two
  auxiliary lemmas; I saw that text and did not audit it.
- Mathlib, relative to its source root:
  `Mathlib/Combinatorics/SimpleGraph/Basic.lean` (`SimpleGraph.fromRel`,
  `fromRel_adj`, the `LE` instance and `le_iff_adj`, the `SDiff` instance
  and `sdiff_adj`, `edgeSetEmbedding`, `edgeSet`, `mem_edgeSet`, `top_adj`);
  `Mathlib/Combinatorics/SimpleGraph/Copy.lean` (`Copy`, `IsContained`);
  `Mathlib/Combinatorics/SimpleGraph/Maps.lean` (`Hom`);
  `Mathlib/Order/RelIso/Basic.lean` (`RelHom`);
  `Mathlib/Order/Lattice/Nat.lean` (the `InfSet ℕ` instance, `Nat.sInf_def`,
  `Nat.sInf_empty`); `Mathlib/Data/Set/Card.lean` (`Set.ncard`,
  `Set.ncard_eq_zero`, `Set.ncard_singleton`);
  `Mathlib/Data/Finset/Lattice/Fold.lean` (`Finset.sup`, `Finset.sup_empty`);
  `Mathlib/Order/Monotone/Defs.lean` (`Antitone`);
  `Mathlib/Data/Finset/Filter.lean` (`Finset.filter_congr_decidable`);
  `Mathlib/Data/Sym/Sym2.lean` (`Sym2.ind`, `Sym2.eq_iff`).
- Lean core, relative to its source root: `Init/Prelude.lean`, the
  `LE (Fin n)` instance.

## The assignment

**The seven items.** The assignment carries each item of
`docs/verification.md` "Independence and the assignment", in order.

1. Refutation charge: section 1 lists the attacks to try and says that
   agreement is not the goal.
2. Claim statement, convention and consumed rows: section 2 gives the claim
   table, seven questions, the finding on scope it wants, one explicit
   assumption, no added convention, and "Consumed ledger rows: none". That
   list is right: the frozen text names no L-number, and the target rests on
   no corpus claim.
3. Exact subject: section 3.1 names the two files by path with the freeze
   time, and names the pinned corpus revision by its UTC time rather than by
   identifier, which keeps the tracked file free of a commit id. A preparer,
   not the reviewer, made the extraction. Its cut is judged under "The
   subject" below.
4. Contract and checklist: section 4.
5. Durable home: section 5, with the report path, the `util/` folder for
   code and the instruction to keep reasoning in the report.
6. Dependency standing: section 6, with no corpus claim consumed.
7. Batch and second cycle: section 7, which says neither applies.

**Sections 4.1 to 4.6.** I compared each, line by line with its line breaks,
with the rule pages at the commit. 4.1 is the whole body of "Report contract —
void if any part is missing"; 4.2 the whole body of "Audit checklist — the
canonical failure modes"; 4.3 the whole body of "Whole-claim report"; 4.4 the
whole body of the Erdos-specific "Audit checklist"; 4.5 the first paragraph of
`docs/lean_authoring.md` "Statement fidelity and validation", as it says; 4.6
the two verdict-word paragraphs of "Grading and claim standing" and the
verdict paragraph of "Durable reports and current standing", as it says. Every
copy is identical to its source. Item 4 asks for the complete contract and
checklist of `docs/verification.md`, and 4.1 to 4.4 are complete. The closing
paragraph of 4.6, which says what the verdict words mean for a statement
review, is the assignment's own text and is marked as such ("Here the words
mean this").

**Exclusions.** The assignment supplies no private plan, memory, motivating
narrative, sibling review verdict or unrelated approach. Two of its sentences
need a word. First, "The question" states as fact that a mechanical record
shows the development's theorem to have the type `Challenge.lean` writes. That
is the result of a sibling record. It does not answer the question under
review, which is what the target says, and it is given as a premise; but it
bears on the fourth attack of the charge (see "Assignment defects", D3).
Second, "The question" describes the problem in its two-graph form before the
assignment asks the reviewer to decide the scope. This matches the corpus rule
that claims are scoped against the modified Statement, and the next sentence
says that the page carries both statements and the Notes on why. It does not
state the scope answer. I find the descriptions neutral enough; the report
attacked the scope on its own (see "Independence and exposure ruling").

**Facts the assignment gets wrong or cannot show.**

- Sections 2 and 3.1 say the subject holds the claim's "Claim and Covers
  paragraphs". The claim page has no Covers paragraph, and the subject holds
  none. Section 2 corrects this two paragraphs later. Wrong as first written;
  harmless (D1).
- Section 3.1 says `Challenge.lean` is the Formal Conjectures statement "with
  its imports replaced, as its header says". The header records a second
  change, the removal of two attributes. Incomplete, not misleading; the
  report found and described both changes.
- Section 3.2's account of the three files the rebuild added, and the
  mechanical record's result, lie outside my read set and are unchecked here.
  `Solution.lean`'s own header agrees with the first.

Everything else the assignment states about the subject is right: the
target's name, its local notation and the module that defines
`SimpleGraph.sizeRamsey`; that the development states the theorem in
`Erdos561.lean`; that the claim page records the claim as full and has no
Covers paragraph. `docs/verification.md`, which I read in full, carries no
text about this subject, as section 3.3 says of the rule pages.

## The subject

**Unchanged text.** Each section of `mathematical_subject.md` is headed by the
path of the page it was cut from, and each is a contiguous run of that page's
lines at the commit, byte for byte: lines 28 to 83 of the problem page, lines
27 to 42 of the claim page and lines 24 to 88 of the result page. The subject
adds only its title line and the line "Frozen 2026-12-04T04:19:53Z." The
subject's `Challenge.lean` is byte for byte the `Challenge.lean` of the
external tree (compared with `cmp`).

**What was left out, page by page.**

- Problem page: the front matter, title and navigation lines; the Status,
  Source, References and Formalization paragraphs; the whole Current
  assessment (question, origin, known cases, leads, search scope, remaining
  gaps); the generated block of library links. Its standing text (`status`,
  Status, Remaining gaps) belongs outside a blind subject. Its Formalization
  paragraph is the page's own reading of the Formal Conjectures statement
  and is rightly left out. The Origin quotation of the 1978 conjecture is
  context the review did not need: the Notes, which travelled, state the
  two-graph definition and the conjecture's form.
- Claim page: the front matter (including `status: claimed` and
  `scope: full`), Depends on, Standing and Attribution. The Standing
  paragraph contains the page's own verdict that the theorem agrees clause by
  clause with the modified Statement; it must not reach a blind reviewer, and
  it did not. `scope: full` reached the reviewer through the assignment,
  which is right, since the scope is under review. Depends on describes the
  proof's dependencies and Attribution its authorship, both outside the
  remit.
- Result page: the front matter, the Source and Read status paragraphs, What
  it rests on, Proof pointer, Standing and Bears on. Read status and Standing
  are standing text. Two left-out paragraphs carry statements about the
  subject and are mathematical rather than standing, so under item 3 of
  "Independence and the assignment" they could have travelled: What it rests
  on (Mathlib at the tag `v4.33.1`; Formal Conjectures' `sizeRamsey`
  imported by the development's `Erdos561/Core/Defs.lean`; "The development
  defines none of these names itself"; the statement is Formal Conjectures'
  with the notation written out), and Bears on (the formula of the modified
  Statement "for every pair of star forests, stars with one edge included").
  The review did not need them to reach its verdict (D5).

**Nothing kept that a reviewer should not have had.** The kept text is the
problem's statements and the reasons for the modification, the Claim
paragraph, and the result page's statement section. The result page's
sentences that explain the indexing, the empty `Finset.sup` and the truncated
subtraction are claim surfaces under review, not advocacy. The header of
`Challenge.lean` describes what the file is and why its imports are what they
are; it reports no ruling.

## Assignment defects

The report names none of the points below as an assignment defect, but it
discloses D2, D3 and D4 as limitations. Each is resolved here.

- **D1. A Covers paragraph named but absent.** A defect of wording. The
  reviewer handled it soundly: it recorded that there is no Covers paragraph
  and gave the finding on scope that section 2 asks for instead. It leaves
  nothing unsupported.
- **D2. No means to confirm the frozen text.** The contract asks the
  independence section to say whether the frozen subject stayed unchanged,
  and the assignment allowed no command that could show it. A defect; the
  reviewer disclosed it plainly. I resolved it under "The subject": what the
  reviewer read is the pages' text at the commit, and the `Challenge.lean` it
  read is the tree's. The verdict is supported.
- **D3. An attack the read set cannot finish, and an unlisted premise.** The
  charge asks the reviewer to try to show that `Solution.lean` proves other
  statements than `Challenge.lean` writes, while the read set excludes every
  module of the development but `Erdos561.lean`; and the assignment lists one
  explicit assumption but also states the mechanical record's result as a
  fact. A minor defect. The reviewer's handling was sound: check B shows that
  the statement text of `Erdos561.lean`, under that file's namespace and
  opens, elaborates to the challenge's type in the challenge's imports; it
  states that a declaration of the development's own could not be ruled out;
  and it records the record's result as a premise. My read set is no wider,
  so I cannot go further. Under `docs/verification.md` "A separate Lean
  formalization", items 3 and 5, the type identity is the replay receipt's
  finding and the statement review's subject is what `Challenge.lean`'s target
  says. The verdict is supported for that subject; it does not stand in for
  the receipt.
- **D4. The Formal Conjectures pin cannot be checked.** The result page and
  the header of `Challenge.lean` name a Formal Conjectures commit, and the
  package manifest that would show it is outside the read set. The reviewer
  disclosed this. It does not touch the verdict: the target's meaning is fixed
  by the files in the built tree, which the reviewer and I read.
- **D5. Two result-page paragraphs outside the cut.** Not disclosed; the
  reviewer could not have known. I checked them myself. Bears on is true of
  the target (see "The grader's own finding"). Of What it rests on, the part
  inside my read set is true: `Erdos561.lean` lines 104 to 118 are the Formal
  Conjectures statement with `F(s, n)` written out (compared by reading and by
  the report's check B, which I reran). The rest, about the development's own
  modules, lies where D3 lies. The omission leaves the verdict supported.

## Contract, part by part

- **Subject block.** Present and complete: the reviewer by role, fresh
  context, isolation and model; the frozen subject by path with its freeze
  time; the external source as section 3.2 names it; the claim scope and the
  convention (those the Lean files fix); the code location and a concrete
  rerun command, with placeholders where a machine path would stand.
- **Independence section.** Present, within "Subject and independence":
  separation from authorship, the allowed and the actually read material with
  each Lean and Mathlib file and declaration, the state of the frozen subject
  (as far as D2 allowed), and three disclosed exposures. It states facts, not
  a transcript.
- **Restatement.** Present. It unfolds `F(s, n)` to `fromRel`, and
  `sizeRamsey` through `sInf`, `edgeSet.ncard`, `≤`, `\`, `IsContained`,
  `Copy`, `Hom` and `RelHom`; it unfolds `Finset.sup`, `Antitone`, the order
  on `Fin s`, `Finset.Icc` and truncated subtraction. It states the target in
  ordinary words and the claim in the reviewer's words. It does not name the
  default value of `Set.ncard` on an infinite set, which is 0; that default
  cannot arise, since a graph on `Fin N` has a finite edge set. It leaves
  `Finset.filter`, `Finset.univ` and the finite sum unstated, which carry no
  convention at risk here. The part does what the contract asks.
- **Checklist.** Present. Every item of the Erdos audit checklist has a
  verdict with its reason. Each of the seven shared failure modes and each of
  the twelve named patterns is marked, with a reason where it does not apply.
  For "Verifier quotations are claims" the reviewer leaves the check to the
  grader. I made it: the subject characterizes Comparator's method (in the
  header of `Challenge.lean`), not a ruling, and the only ruling it relies
  on, the mechanical record's, is stated in the assignment and is outside my
  read set (D3).
- **Weakest steps.** Present: three steps, each rederived and placed in the
  argument (type identity, hosts on `Fin N` with colourings as subgraphs, and
  default values). The second is a correct transfer argument; the third
  composes checks F and G correctly.
- **Strongest attack.** Present: defaults, the index shift and the classical
  context, each shown to fail with a named check, and the scope attack.
- **Premises.** Present: no consumed corpus claim, the explicit assumption of
  section 2, the premise from the mechanical record, and each external
  interface with its reading depth.
- **Findings on the table and on scope.** Present: a finding on each of the
  three rows, on each of the seven questions, on the asserting sentences of
  the Claim paragraph, and the scope finding that stands in for the absent
  Covers paragraph, with each element section 2 asks for.
- **Verdict and limitations.** Present: refutation-failed, written in full,
  with five limitations, and no grading.

No part is missing, and each does what the contract asks.

## Independence and exposure ruling

**The reviewer.** The report's independence facts qualify it: a fresh
context given only its operating instructions and the assignment, no part in
the authorship, no search, network or contact, and a distinct grader.

**Each exposure, by the content test.**

1. The corpus root agent-instruction file and organization-wide guidance in
   the reviewer's context. The same corpus file reached my context too: it
   holds general repository rules and notes on the private copy and says
   nothing about Problem 561, this claim, the card or the development.
   Nothing in the report could only have come from it, and no attack follows
   it. Immaterial.
2. The entry names of the rebuild's working folder. Names only, none opened.
   That a replay and an axiom print exist is what the assignment itself says
   of the mechanical record. Nothing in the report depends on them.
   Immaterial.
3. The two file names in the card's `evidence/verify/` folder,
   `_index.md` and `replay_receipt.md`, neither opened. The assignment
   already tells the reviewer that a mechanical record exists. Immaterial.
4. Not listed as an exposure but disclosed under material read: Lean's
   `Lean/Elab/GuardMsgs.lean`, read to write a check. It lies outside the
   letter of section 3.3, item 4, since no target definition reaches it, and
   it holds no text about the subject. Immaterial.

The direction and strength of the attacks follow the assignment's charge, not
any exposed material: the report attacks defaults, indexing, the context of
the development and the scope, each of which the charge names. The
independence record is complete and the review's context is clean.

**My own exposures.**

- The corpus root agent-instruction file entered my context when I first
  read a file in the corpus checkout; organization-wide guidance was in it
  from the start. Neither says anything about this subject.
- For the subject check I read the three pages in full at the commit,
  including their standing text: the problem page's status, Status paragraph,
  Formalization paragraph and Remaining gaps; the claim page's front matter,
  Standing paragraph (which records the page's own reading that the theorem
  agrees with the modified Statement) and Attribution; the result page's Read
  status, What it rests on, Proof pointer, Standing and Bears on. I used them
  only to judge the cut. My finding below rests on the Lean files and my own
  compiles, not on that text.
- In a listing of my own temporary folder, two file names appeared that I
  did not create and that have nothing to do with this subject. I opened
  neither.
- In `Erdos561.lean`, which the read set allows, I saw the proof text of the
  theorem and of two auxiliary lemmas. I did not audit it or use it.

## The grader's own finding

**The target.** `Challenge.lean` states, in `namespace Erdos561` under
`open SimpleGraph`: for all `s t : ℕ` with `1 ≤ s` and `1 ≤ t`, and all
`n : Fin s → ℕ` and `m : Fin t → ℕ` that are `Antitone` with every value at
least 1, `sizeRamsey F(s, n) F(t, m)` equals the sum over `k ∈ Icc 2 (s + t)`
of the `Finset.sup` of `n i + m j - 1` over the pairs with
`(i + 1) + (j + 1) = k`.

**The definitions, read in their files.**

- `SimpleGraph.fromRel r` has `Adj a b := a ≠ b ∧ (r a b ∨ r b a)`
  (`Mathlib/Combinatorics/SimpleGraph/Basic.lean`). With the notation's
  relation, two pairs `(i, a)` and `(j, b)` are adjacent exactly when they are
  distinct, `i = j`, and `a = 0` or `b = 0`. So `F(s, n)` is the
  vertex-disjoint union over `i < s` of the stars with centre `(i, 0)` and
  leaves `(i, 1), …, (i, n i)`: the star `K_{1,n_i}`.
- `sizeRamsey G H` (`SizeRamsey.lean`, lines 43 to 48) is `sInf` of the set
  of `m` such that some graph `F` on some `Fin n` has `F.edgeSet.ncard = m`
  and, for every `R ≤ F`, `G.IsContained R ∨ H.IsContained (F \ R)`. Here
  `R ≤ F` is adjacency inclusion on the same vertices, `F \ R` keeps the
  edges of `F` not in `R`, and `IsContained` is `Nonempty (Copy _ _)`, a
  `Copy` being an injective `RelHom` of adjacency: a subgraph, not
  necessarily induced. `edgeSet` is the set of unordered adjacent pairs, so
  `ncard` counts edges; its default 0 on an infinite set cannot arise on
  `Fin n`. `sInf` on `ℕ` is the least element of a nonempty set and 0 on the
  empty set (`Mathlib/Order/Lattice/Nat.lean`). The `Fintype` arguments are
  unused.
- `Finset.sup` is a fold of `⊔` from `⊥`, on `ℕ` the maximum with 0 for the
  empty set (`Mathlib/Data/Finset/Lattice/Fold.lean`). `Antitone f` is
  `∀ a b, a ≤ b → f b ≤ f a` (`Mathlib/Order/Monotone/Defs.lean`), and `≤` on
  `Fin n` compares values (`Init/Prelude.lean`). `n p.1 + m p.2 - 1` parses as
  `(n p.1 + m p.2) - 1`, truncated.

The report's account of each of these definitions is right.

**Each row.** The target states the Claim paragraph: the same star forests,
the same range of parameters ($s,t\ge1$, weakly decreasing leaf counts at
least 1, single-edge stars included), the two-graph number with $F_1$ red and
$F_2$ blue, minimised over all finite hosts (every finite graph is isomorphic
to one on some `Fin N`, with the same edges, colourings and copies), and the
same sum with indices shifted by one. Its sentences "The ranges include stars
with one edge" and "Robert Leshner claims the full two-graph formula", as to
the formula, are true of the target. It states the theorem of the result page
and the formula of the modified Statement in the same way. The result page's
two quotations are runs of their sources, lines 104 to 118 of `Erdos561.lean`
and lines 43 to 48 of `SizeRamsey.lean`, and the declaration stands under
`open SimpleGraph Finset` and `open scoped Classical` in `namespace Erdos561`
(lines 9 to 13). `Challenge.lean` differs from the Formal Conjectures file in
the tree only in its header comment, its imports and the two attributes
(compared with `diff`).

**The attacks the report says failed.** I reran the report's file, copied
outside the tree, with the command of the grading task. It exited with status
0 and printed exactly the block the report quotes. The checks do what the
report says. Check A ties the target's type, by `rfl`, to the definitions the
later checks use. Check B's two `#guard_msgs` blocks pass only because the
guarded comparisons fail, so the guard can fail. Checks E and F prove the
indexing, the nonempty maxima and the positive right-hand side for all
parameters. Check G proves the characterisation of `sizeRamsey G H = e` for
`e ≥ 1`. The evaluations of check H agree with my hand computations (1, 5,
10, and 1 for the zero-indexed reading). The report's argument that the
defining set is nonempty ($s+t-1$ stars with $n_1+m_1-1$ leaves) is correct.

**Attacks of my own.** I wrote
`library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/util/grader_target_checks.lean`.
It imports `Challenge` only and never uses the target's proof.

1. *Instance choice.* The report showed that the development's text elaborates
   to the same term as the challenge; I asked whether a different instance
   could change the meaning at all. `sizeRamsey_fintype_irrel` proves by `rfl`
   that `sizeRamsey` takes the same value for any two `Fintype` instances, and
   `filter_decidable_irrel` that a filter is the same for any two
   decidability instances. `open scoped Classical` adds only a decidability
   instance, and the only decidability instance the statement takes is the
   filter's. So the classical context of the development cannot change what
   the target says, whichever instances it selects; a different instance
   could only make the term differ for Comparator, which is the mechanical
   record's concern.
2. *The size Ramsey number on the target's own graph.* The report computed
   only the right-hand side. `sizeRamsey_K2_K2` proves, from the definitions,
   that `sizeRamsey F(1, (1)) F(1, (1)) = 1`: the complete graph on `Fin 2`
   arrows, and an arrowing host with no edge is impossible. With
   `target_is_concl`, which ties the target's type to my definitions by
   `rfl`, `target_holds_at_K2` shows that the target's conclusion holds at
   $s=t=1$, $n=m=(1)$, as $\hat R(K_2,K_2)=1$ requires. The leg can fail: a
   one-colour reading (both graphs sought in $R$), an empty defining set, or
   containment taken the other way would each give a value other than 1.
3. *The colour order.* The target puts $F_1$ in the red graph $R$ and $F_2$ in
   $F\setminus R$, as the claim does. Even so, a swap could not mislead: the
   set of pairs with $i+j=k$ is carried to itself by exchanging $(s,n)$ with
   $(t,m)$, so the right-hand side is symmetric, and $\hat R(G,H)=\hat R(H,G)$
   by exchanging the colours.
4. *The scope.* The erdosproblems.com wording defines only the one-graph
   number. One could read its $\hat R(F_1,F_2)$ as "every colouring has a
   monochromatic $F_1$ or a monochromatic $F_2$". Under that reading the
   asserted formula is false: for $s=t=1$, $n=(1)$, $m=(5)$ a single edge
   already has a monochromatic $K_2=F_1$, so the value is 1, while the sum is
   $1+5-1=5$. That reading cannot be the problem's intent, and the Notes fix
   the two-graph reading of [BEFRS78]. Under `docs/anatomy.md` "Problems and
   claims", claims are scoped against the modified Statement, which the target
   gives in full. The record of the claim as `full` is accurate.

The compile command, run from the corpus root with a copy of the file placed
in a folder inside the rebuild's work folder and outside the external tree:

```sh
nice -n 19 sandbox-exec \
  -f library/ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/util/build.sb \
  -D WORK=<rebuild work folder> env TMPDIR=<rebuild work folder>/tmp \
  lake +v4.33.1 -d <extracted external tree> env \
  lean --root=<folder holding the copy> <folder holding the copy>/grader_target_checks.lean
```

On 2026-12-04 it exited with status 0, with no error or warning, and printed
exactly:

```text
'Grader561.target_is_concl' depends on axioms: [propext, Classical.choice, Quot.sound]
'Grader561.sizeRamsey_fintype_irrel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Grader561.filter_decidable_irrel' depends on axioms: [propext, Quot.sound]
'Grader561.sizeRamsey_K2_K2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Grader561.target_holds_at_K2' depends on axioms: [propext, Classical.choice, Quot.sound]
```

No check depends on `sorryAx`.

**The Bears on sentence (D5).** "The formula of the modified Statement, for
every pair of star forests, stars with one edge included" is true of the
target.

**My finding.** The target `Erdos561.erdos_561`, read with the definitions it
reaches, states each of the three rows faithfully, for exactly the pairs of
star forests the claim covers, and the scope `full` is accurate. I found no
defect and no witness.

## Rulings on the report's findings and limits

**Findings.**

- Question 1, the star forests: faithful. Upheld.
- Question 2, the indexing: faithful. Upheld.
- Question 3, the maximum, with no empty set in range: faithful. Upheld.
- Question 4, the subtraction, exact under the hypotheses: faithful. Upheld.
- Question 5, the order hypotheses, satisfiable: faithful. Upheld.
- Question 6, the size Ramsey number, with no default carrying the equation:
  faithful. Upheld, including the transfer to all finite hosts and the remark
  on infinite hosts.
- Question 7, the statement as a whole: faithful. Upheld.
- Row 1, the Claim paragraph: faithful; its asserting sentences true of the
  target; no finding on the two proof-route sentences. Upheld. Declining the
  route sentences is within the remit: they describe the proof, which the
  assignment excludes, and the target says nothing about them.
- Row 2, the result page: faithful; quotations exact; "every subgraph $R$"
  harmless. Upheld; I checked the quotations and the line numbers.
- Row 3, the modified Statement: faithful. Upheld.
- Scope: the target answers the problem as the page poses it, in full.
  Upheld, with the precision under "Disagreements".
- No sentence of the claim or the result page needs a change. Upheld.
- Further observations (the `diff` against Formal Conjectures, the remark in
  `Solution.lean`, check B): each true. Upheld.
- The checklist verdicts: upheld as given.

**Limitations.**

- Statements only; the proof and the route sentences are not assessed.
  Accepted: that is the commissioned scope.
- The type identity rests on the mechanical record; a declaration of the
  development's own is not ruled out. Accepted as a true limit (D3); it marks
  what this grade does not cover.
- The Formal Conjectures commit is unchecked. Accepted; it does not touch the
  verdict (D4).
- The frozen files were not compared with the freeze. Resolved by this grade
  (D2): they are the frozen text.
- The exposures' materiality. Ruled immaterial above.

## Disagreements with the report

- The report says the Statement "as worded is defined only when $F_1=F_2$".
  I read it more strictly: the wording defines only a one-argument number,
  so $\hat R(F_1,F_2)$ is undefined as written in every case, and reading
  $\hat R(G,G)$ as $\hat R(G)$ is a convention. A reading as "a
  monochromatic $F_1$ or a monochromatic $F_2$" is possible and makes the
  formula false (attack 4). This does not change the scope finding, which
  rests on scoping against the modified Statement.
- The report's Source and verdict fidelity item does not mention the result
  page's statement that `Erdos561.lean` is published under the MIT License.
  `Erdos561.lean` carries no licence header, and the repository's licence
  file is outside the read set, so neither the reviewer nor I can check it.
  It has no bearing on the target's meaning.
- The restatement omits the default value of `Set.ncard` on infinite sets,
  one of the conventions the charge names. It cannot arise here, as above.

None of these is a disagreement with the verdict.

## Grade

**PASS.** The report meets every part of the contract, its independence
record is complete, and each exposure is immaterial. The assignment's
defects (D1 to D5) are resolved and leave the verdict supported.

**Verdict accepted: refutation-failed**, with the meaning section 4.6 of the
assignment gives it here: every target states its part of the claim
faithfully, and, there being no Covers paragraph, the finding that the claim
is full against the problem page's modified Statement survives attack.

No change to any page is called for.

## Accepted judgment

This grade accepts that the Lean target `Erdos561.erdos_561`, as
`Challenge.lean` states it with Formal Conjectures' `SimpleGraph.sizeRamsey`
and Mathlib's definitions, says what the claim page's Claim paragraph says,
what the library card's result page states as the theorem, and what the
problem page's modified Statement asks to prove: for all $s,t\ge1$ and all
weakly decreasing leaf counts at least 1, the least number of edges of a
finite graph every red-blue colouring of which has a red $F_1$ or a blue $F_2$
equals $\sum_{k=2}^{s+t}\max_{i+j=k}(n_i+m_j-1)$. It accepts that the claim's
scope, full, is accurate.

It does not cover the following. That the development's theorem has the type
`Challenge.lean` writes, and that its proof is correct, are the subject of the
mechanical record, which this grade did not read. It does not say that the
result is new, or whose it is. It accepts no written proof and no proof-route
sentence. It asserts no numerical tier.
