---
name: integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/grade
title: "Grade: statement-fidelity review of the Problem 535 targets"
desc: |
  Pass for the statement-fidelity report on the five Problem 535 targets, with
  the verdict refutation-failed accepted, the scope found full and no change
  to a page required; four points about the assignment are resolved.
created: 2026-12-03T07:25:49Z
updated: 2026-12-03T07:25:49Z
---

# Grade: statement-fidelity review of the Problem 535 targets

***

## Subject and independence

**Grader.** An independent grader, distinct from the reviewer and from the
authors of the claim page, the problem page and the Lean development. The
grader worked in a fresh context, given only its grading task, which names
what is graded, the rules, the material that may be read and the record to
write. The grader took no part in writing the pages, the Lean development or
the report, did not prepare the subject, and worked in isolation: no network,
no contact with anyone, no other agents. Model: Claude Opus 5.5, the model the
reviewer also discloses; the rules require distinct fresh contexts, not
distinct models.

**Date of examination.** 2026-12-03 (UTC).

**What was graded.**

- The report:
  `library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/review.md`.
- The assignment it answers:
  `library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/assets/statement_fidelity/assignment.md`.
- The report's support files, in
  `library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/util/`:
  `fidelity_checks.lean`, `print_challenge.lean` and `print_solution.lean`.

**The reviewed subject**, frozen 2026-12-03T06:53:12Z:

- `library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/assets/statement_fidelity/mathematical_subject.md`;
- `library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/assets/statement_fidelity/Challenge.lean`.

**The external source.** The public repository `plasma-ai/erdos-535` at
commit `f71f5b894d008b4ddafe13754b350b7fb3417692`, on Lean and Mathlib
`v4.35.0`, read in an extracted, built copy. Paths in that tree are given
relative to its root, Mathlib paths relative to the pinned Mathlib source root,
and Lean core paths relative to the Lean source root of toolchain `v4.35.0`.

**Rules applied.** `docs/verification.md` in full; `docs/anatomy.md`,
sections "Tiers" and "Problems and claims"; `docs/lean_authoring.md`, sections
"Statement fidelity and data discipline" and "Statement fidelity and
validation"; each read at the corpus commit of the freeze time.

**Material read.**

- The grading task; the report and its three support files; the assignment;
  the two subject files.
- The three rule pages: `docs/verification.md` in full; of the other two, the
  list of headings and the named sections; and a word search of all three for
  terms of this subject, which found none.
- For the subject check only, the two pages the subject's headings name, at the
  commit and in full: `wiki/problems/integer_sequences/E0535/_index.md` and
  `wiki/problems/integer_sequences/E0535/claims/2026_12_01_plasma_ai.md`.
- In the external tree: `Challenge.lean`, `Solution.lean`,
  `Erdos535/Statement.lean` and `Erdos535/FinalAssembly.lean` in full; of
  `Erdos535/OptimalBase.lean` lines 1–32, of `Erdos535/SharpUpper.lean` lines
  1–19 and of `Erdos535/StrongSharp.lean` lines 1–16 (imports, `open` lines
  and the six definitions `Challenge.lean` repeats), located by a search that
  printed only those six definition lines.
- Mathlib: `Mathlib/Order/Lattice/Nat.lean` (the `SupSet ℕ` instance,
  `Nat.sSup_def`, `Nat.sSup_of_not_bddAbove`, `Nat.sSup_mem`);
  `Mathlib/Algebra/Order/Archimedean/Real/Basic.lean` (the `SupSet ℝ`
  instance, `Real.sSup_def`, `Real.sSup_empty`, `Real.sSup_of_not_bddAbove`);
  `Mathlib/Analysis/SpecialFunctions/Log/Basic.lean` (`Real.log`);
  `Mathlib/Analysis/SpecialFunctions/Pow/Real.lean` (`Real.rpow`,
  `Real.rpow_def_of_nonneg`, `Real.rpow_zero`, `Real.zero_rpow`);
  `Mathlib/NumberTheory/ArithmeticFunction/Misc.lean`
  (`ArithmeticFunction.cardFactors`, the notation `Ω`, `cardFactors_apply`,
  `cardFactors_zero`, `cardFactors_one`, `cardFactors_eq_one_iff_prime`,
  `cardFactors_apply_prime_pow`); `Mathlib/Data/Nat/Factors.lean`
  (`Nat.primeFactorsList`); `Mathlib/Logic/Pairwise.lean` (`Set.Pairwise`);
  `Mathlib/Data/Set/Defs.lean` (`Set.ofPred`);
  `Mathlib/Order/Interval/Finset/Nat.lean` (`Nat.card_Icc`);
  `Mathlib/Data/Finset/Card.lean` (`Finset.exists_subset_card_eq`);
  `Mathlib/Data/Nat/Prime/Basic.lean` (`Nat.coprime_primes`). Lean core:
  `Init/Data/Nat/Gcd.lean` (`Nat.gcd`).

**Computation.** The grader reran the report's three Lean files and compiled
one file of its own, kept as
`library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/util/grader_item5_finiteness.lean`.
Each was compiled with this command, where `<tree>` is the built copy of the
external tree and `<file>` the file's path:

`nice -n 19 lake +leanprover/lean4:v4.35.0 -d <tree> env lean <file>`

The outputs are reported under "Contract, part by part" (the report's files)
and "The grader's own finding" (the grader's file).

## The assignment

**The seven items of "Independence and the assignment".**

1. *Refutation charge.* Present (section 1), with the specific failures to
   look for: a weaker, stronger or different target, Lean and Mathlib default
   values, unsatisfiable hypotheses, a different statement in `Solution.lean`,
   an overreaching Covers paragraph, and the checklist.
2. *Claim statement, convention and consumed rows.* Present (section 2). The
   claim is the Claim and Covers paragraphs read against the Statement; the
   table maps each part to its Lean names; the assignment adds no convention
   and leaves the Lean conventions to be judged. "Consumed ledger rows: none"
   is correct: neither paragraph names a native corpus claim, and the claim
   page's own "Depends on" paragraph, outside the subject, names none either.
3. *Exact subject.* Present (section 3): the two frozen paths, the freeze time,
   the external repository at its commit, the read list and the exclusions.
   The corpus commit is identified by its freeze time, as convention 9 (Paths
   and dates, not hashes) requires of a filed text. One statement about the cut
   is inaccurate; see "Assignment defects", D1.
4. *Complete checklist and contract.* Present (section 4). The grader compared
   each copied section with the rule pages at the commit. Section 4.1 equals
   "Report contract — void if any part is missing", 4.2 equals "Audit
   checklist — the canonical failure modes", 4.3 equals "Whole-claim report",
   and 4.4 equals the Erdos "Audit checklist", each character for character
   from the line after its heading to the next heading. Section 4.5 equals the
   first paragraph of "Statement fidelity and validation", as it says. The
   three paragraphs that section 4.6 quotes occur verbatim, line breaks
   included, in "Grading and claim standing" and "Durable reports and current
   standing". Section 4.6's last paragraph is the assignment's own statement of
   what the verdict words mean for this review, and it is marked as such. The
   copies are complete and unchanged.
5. *Durable home.* Present (section 5): the report path, the `util/` folder
   for code, and scratch work kept outside the workspace.
6. *Dependency standing.* Present (section 6): no corpus claim is consumed, so
   none is checked.
7. *Batch leg and second cycle.* Present (section 7): neither applies.

**Exclusions.** The assignment carries no private plan, memory, motivating
narrative, explanation of why the claim should be true, sibling verdict or
unrelated approach. Its paragraph on the supremum default points the reviewer
at a possible defect and gives no reason to agree. The rule pages hold no text
about this subject (word search above), as section 3.3 says.

**Neutrality and accuracy.** The descriptions are neutral: the opening
paragraph reports the claim's own ground for recording itself as full without
endorsing it. Three statements are inaccurate:

- The opening paragraph says that the five numbered results are "all in terms
  of a constant $b_r$". Items 1 and 3 do not mention $b_r$; they carry unnamed
  constants (D2).
- Section 3.1 says the subject is cut "under `docs/verification.md`
  'Independence and the assignment', item 3", but four of its blocks come from
  the problem page's Current assessment, which item 3 says does not travel
  (D1).
- Section 2 tells the reviewer to read only the repeated definitions in three
  modules, while section 3.3 lists those modules whole and gives no means to
  find the definitions without seeing other lines (D3).

Everything else the assignment states as fact about the subject checks out:
the Statement's wording, the five items' division into two about $f_r(N)$ and
three about the stronger variant, `Challenge.lean` written from Mathlib alone
(its imports are three Mathlib modules), and the identity of the two copies of
`Challenge.lean`.

## The subject

**Verbatim.** Each block of `mathematical_subject.md` occurs exactly once, in
order, in the page its section heading names. From the problem page: the
Statement and Formulation paragraphs, adjacent on the page; and four
consecutive blocks from under its "Current assessment" heading (the paragraph
"The 1962 and 1964 origins", its display, its continuation, and the paragraph
"The exponent $1/2$ and the fixed-$k$ record"). From the claim page: the Claim
paragraph, its numbered list and the Covers paragraph, contiguous. Nothing in
them is changed; the links are kept, as the assignment says.

**Left out of the problem page:** the front matter, with its status and claim
fields; the line linking the claims folder; the three Status paragraphs; the
Source and References paragraphs; the Formalization paragraph; and, from the
Current assessment, its first paragraph (the erdosproblems.com question,
commentary and thread), "The dangling key", "The sunflower route to
$N^{o(1)}$", the paragraph on this claim's development, "Forum and AI-assisted
items", "Search scope" and "Remaining gaps"; and the generated block of linked
library material.

**Left out of the claim page:** the front matter, with its status, claim and
scope fields, and the paragraphs "Who proved what", "Argument and
formalization", "Standing" and "Depends on".

**Nothing the review needed was left out.** The left-out text that bears on
what the targets state, or on the Covers paragraph, repeats what the review
had: the erdosproblems.com commentary repeats that Erdős conjectured the lower
bound's order to be an upper bound, which the kept paragraphs report from his
papers; the Formalization paragraph says that formal-conjectures states
`erdos_535` as the conjectured upper bound, which `Challenge.lean`'s own
documentation also says; "Argument and formalization" maps the items to the
five declarations, which the assignment's table reproduces; and "Depends on"
names no native claim. The rest is standing, attribution, search records, or
the authors' own account of why the claim is full, which is advocacy and
rightly excluded.

**Kept material.** The four blocks from the Current assessment are the only
kept text that the cut of item 3 does not admit by name. Each of their
sentences reports what a source says, notes which sources are held ("This
sentence and the erdosproblems.com commentary are the only attestations here
of the Abbott–Hanson bound, the paper not being held."), remarks on the
formal-conjectures file ("The formal-conjectures file encodes this corrected
form."), or places the Abbott–Gardner theorems outside the question because
they let $k$ grow. None states this claim's standing, an acceptance, a review
or a reason to agree. They are the mathematical context the Covers paragraph's
sentences about Erdős's conjecture, display (8) and display (4.3) need, which
the Exclusions paragraph places in the frozen subject. Nothing kept is material
a reviewer should not have had.

**`Challenge.lean`.** The subject's `Challenge.lean` and the external tree's
`Challenge.lean` are byte for byte identical (compared with `cmp`).

**Exposure.** Reading the two pages in full exposed the grader to their
standing text (Status, Standing, the front matter and the Current assessment's
paragraph on this claim). None of it is used in any finding of this grade; it
served only to establish what was left out.

## Assignment defects

The report discloses no assignment defect under that name. Its Exposure section
records the consequence of D3, and its Row 1 finding answers the question D4
raises. The grader finds and resolves these:

- **D1. The cut takes four blocks from the Current assessment.** A defect in
  the letter of item 3, which the assignment does not disclose and which the
  reviewer, without the pages, could not detect. It is harmless: the blocks
  carry source accounts and no standing (see "The subject"), and the verdict
  does not rest on anything the rule meant to keep out. It leaves the verdict
  supported.
- **D2. "All in terms of a constant $b_r$".** A misdescription of items 1 and
  3, which the report should have disclosed and did not. It did not mislead the
  reviewer, whose C5 finding says that items 1 and 3 carry unnamed constants.
  Immaterial; the verdict stays supported.
- **D3. Conflicting read instructions for three modules.** The reviewer
  followed the narrower instruction, located the definitions with a search
  that printed the first line of every declaration in those modules, and
  disclosed what it saw. The handling was sound and the disclosure complete;
  the exposure is ruled immaterial below. The verdict stays supported.
- **D4. The table assigns "the sentence that $b_r$ is finite" to
  definitions.** No definition states finiteness. The table says it only maps
  parts to Lean names, and the next paragraph asks the reviewer to decide the
  point, so this is an imprecision rather than a defect. The reviewer decided
  it soundly (Row 1: no target states it, but the targets entail it).
- **Consumed rows.** No consumed row was omitted.

No defect left anything unread that the grade needed.

## Contract, part by part

- **Subject block: present and adequate.** Reviewer role and independence
  facts, model disclosed; the frozen subject by path and freeze time; the
  external source as section 3.2 names it; claim scope and convention; the date
  of examination; code locations, the compile command and what each file
  printed. No corpus commit id, machine path or person's or agent's name.
- **Independence section: present and adequate.** It lists allowed and
  actually read material with Lean and Mathlib paths, states that the frozen
  subject was read unchanged (with the `cmp` comparison) and discloses three
  exposures.
- **Restatement with definitions unfolded: present and adequate.** Every
  definition the targets reach is unfolded to Mathlib and Lean core names: the
  suprema of ℕ and ℝ with their defaults, `Real.log`, real and natural powers,
  `Ω` through `Nat.primeFactorsList`, `Set.Pairwise`, `Nat.gcd`, and
  `Finset.Icc`. `Filter.atTop`, `Filter.Eventually`, `Filter.Tendsto` and
  `nhds` are taken in their standard meaning, and the report says so; their
  meaning is not in doubt, and the printed terms show the metric topology on ℝ.
  The grader checked each account the report gives against the source (see
  "The grader's own finding"); all are accurate. Each target is stated in
  ordinary words before the comparison, with quantifier order and hypotheses.
- **Erdos audit checklist: present and adequate.** All ten items carry a
  verdict, with reasons where an item does not apply.
- **Shared canonical failure modes: present.** All seven are marked.
- **Named patterns: present.** All twelve are marked. The two neighboring
  disciplines are not mentioned; neither applies, since no statistical
  inference is made and the Limitations match each check to its coverage.
- **Weakest steps: present and adequate.** Three are rederived: the meaning and
  finiteness of $b_r$, the step from item 2 to item 1 with a matching lower
  bound, and the finite-set formulations of $f_r(N)$ and $H_r(k)$. Each says
  how it composes with the findings it supports.
- **Strongest attack: present and adequate.** The default-supremum attack on
  $b_r$, with the reason it fails, and eight further attacks with reasons.
- **Premises: present and adequate.** No consumed corpus claim; the explicit
  assumption of section 2; the declarations relied on with reading depth.
- **Findings on the claim table: present for all six rows.**
- **Findings on the Covers paragraph: present for all seven sentences**, each
  of which asserts something.
- **Scope finding: present.** It answers "in full" and refers one rules point
  to the grader, which is ruled on below.
- **Verdict and limitations: present.** The verdict is written in full,
  **refutation-failed**, with five limitations.

**Reproduction of the report's code.** The grader reran all three files with
the command above. `util/print_challenge.lean` and `util/print_solution.lean`
each printed 171 lines with exit status 0 and no error or warning, and `diff`
of the two outputs printed nothing, as the report says. The printed terms match
the source text of `Challenge.lean` and show `Real.log` at every logarithm,
`Real.rpow` in item 1, in `baseCandidates` and in item 4, the natural power in
items 3 and 5, and `instDecidableEqNat` in `SunflowerFree`.
`util/fidelity_checks.lean` exited with status 0, printed the statement of
`erdos_535` with both logarithms as `Real.log`, and printed for each of its
five theorems that it depends on `[propext, Classical.choice, Quot.sound]`,
with no warning, as the report says. The checks prove what the report says
they prove. The failing inputs the report names for checks 2 and 3 are
correct: at $r=2$ the two singletons form a forbidden pair, and with base
$2+b_r$ in item 5 the bound at $k=1$ no longer contradicts
$\texttt{strongExtremal}\ r\ 1\ge2$.

Every part of the contract is present and does what the contract asks.

## Independence and exposure ruling

**The reviewer qualifies as independent.** The report records a fresh
context, isolation, no part in the authorship and no sight of the authoring
context, and the material it read stays within the assignment's lists. Nothing
in the report draws on text outside them, apart from the disclosed exposures.

**Exposure 1: first lines of other declarations in three modules.** The
reviewer saw the names and first lines of theorems such as
`two_mem_baseCandidates`, `baseCandidates_bddAbove` and `two_le_optimalBase`,
and one docstring about two singletons. These modules are on the read list;
only section 2's narrower instruction was exceeded. By the content test the
exposure is immaterial. Nothing in the report could only have come from it:
that two singletons give the candidate $2$ is immediate from the definition,
and the boundedness the report establishes is derived from the target
statements by its own kernel-checked proof, not from the development's
theorems. The allowed `Erdos535/FinalAssembly.lean` shows the same facts, since
it states `optimalBase_bounded` and calls `two_le_optimalBase`. The direction of
the strongest attack follows section 2 of the assignment, which raised the
supremum default itself, and the strength of the charge did not weaken: the
report tests the default case directly.

**Exposure 2: loading `Solution`.** Compiling `util/print_solution.lean` loads
the compiled modules of the whole development, but only the named declarations
printed. No text of other modules reached the reviewer. Immaterial.

**Exposure 3: general instruction files.** The organization-wide and the
corpus repository's root instruction files were in the reviewer's context.
The grader had the same files in its own context and confirms that they hold
general working rules and no text about this problem, claim or development.
Immaterial.

**The grader's own exposures.** (a) The full text of the problem page and the
claim page at the commit, read for the subject check, including their standing
text; none of it is used in any finding here. (b) The same two general
instruction files as the reviewer. (c) A listing of the report's folder and its
`util/` folder, which the task names. (d) The names of declarations in modules
off the read list that `Erdos535/FinalAssembly.lean` and the report mention;
none was opened. (e) Loading the compiled `Solution` modules when rerunning
`util/print_solution.lean`; only the named declarations printed.

## The grader's own finding

**Definitions.** The grader read `Challenge.lean`, `Solution.lean`,
`Erdos535/Statement.lean`, `Erdos535/FinalAssembly.lean` and the six repeated
definitions, and the Mathlib and Lean sources listed above. The report's
account of every definition it cites is accurate: the ℕ supremum is the least
upper bound of a bounded set and $0$ otherwise; the ℝ supremum is the least
upper bound of a nonempty bounded set and $0$ otherwise; $\log 0=0$ and
$\log x=\log|x|$; for $x>0$, $x^y=e^{y\log x}$, with $0^0=1$ and $0^y=0$ for
$y\ne0$; $\Omega(n)$ is the length of the prime factorization listed with
multiplicity, with $\Omega(0)=\Omega(1)=0$; `Set.Pairwise` ranges over
distinct elements; `Nat.gcd` is the ordinary gcd. The definitions in
`Erdos535/Statement.lean`, `Erdos535/OptimalBase.lean`,
`Erdos535/SharpUpper.lean` and `Erdos535/StrongSharp.lean` have the same text
as in `Challenge.lean`, and `Solution.lean` states the five theorems with the
same text and the same `open` lines; the rerun comparison of elaborated terms
confirms that the definitions and targets are identical in the two
environments.

**Each row.**

- *Definitions.* `f r N` is the claim's $f_r(N)$: subsets of $\{1,\ldots,N\}$
  (so $0$ is excluded), no $r$-subset with a common pairwise gcd, and the
  supremum is attained because the sizes are bounded by $N$ and the empty set
  is admissible. `AllBigOmega` and `NoConstantPairwiseGcdCoprimeSubsets` are
  the claim's conditions on $H_r(k)$; the condition $d>0$ is automatic for
  positive integers. `baseCandidates` and `optimalBase` give the claim's $b_r$
  once the candidate set is bounded: a finite $m$-uniform family over any
  ground set relabels injectively into ℕ with its size and intersections kept,
  so each $S_r(m)$ is attained over ℕ and the two suprema coincide.
- *Item 1 and `erdos_535`.* Same quantifiers ($c>0$ after $r$, then
  eventually in $N$), same inequality, real logarithms. Faithful.
- *Item 2 and `erdos_535_sharp`.* A full limit of the claim's normalized
  logarithm to $\log b_r$; the defaults $\log0$ and $x/0$ occur only at
  $N\le1$. The "that is" form is equivalent. Faithful.
- *Item 3 and `erdos_535.variants.sunflower_strong`.* Bounding every finite
  admissible set by $c_r^k$ is equivalent to $H_r(k)\le c_r^k$ for the true
  maximum, since admissibility passes to subsets and no infinite admissible set
  can then exist. Faithful.
- *Items 4 and 5.* With `strongExtremal r k` equal to $H_r(k)$ (attained, by
  item 3) and `optimalBase r` equal to $b_r$, both are the claim's sentences;
  the value $x^{1/0}=1$ at $k=0$ does not affect the limit. Faithful.
- *"Then $b_r$ is finite".* No target states it. The conjunction of the
  targets entails it, so the five targets together are equivalent to the
  Claim paragraph: the targets give finiteness, and with finiteness each
  target states its item; conversely the claim's sentences give each target.

**The Covers paragraph.** Every asserting sentence is true of the targets. The
Statement asks for an estimate. Item 1 is the bound the subject reports as
Erdős's conjecture: display (7) of 1964 as a consequence of the sunflower
conjecture, display (11) of 1969, the 1970 remark that "the lower bound seems
to give the right order of magnitude", and conjecture (4.1) of 1973 for $r=3$.
It is of the order of the lower bound $2^{c_t\log n/\log\log n}$. Item 2 gives
$\log f_r(N)\sim\log b_r\cdot\log N/\log\log N$, since $\log b_r>0$, and settles
the existence of the limit (8) that Erdős called "[v]ery likely"; calling that
the question of his paper is a fair reading, and the shift by one in his
$f_t(n)$ does not change the limit. Items 3 to 5 concern (4.3), whose
condition the subject describes exactly as $H_r$ encodes it, and item 4 gives
its exponential rate $1+b_r$. The answers that involve $b_r$ give no value of
it. Item 2 implies item 1 and adds a matching lower bound.

**Attacks the report says failed, rechecked.** The default-supremum attack
fails (confirmed, and strengthened below). The two environments agree
(confirmed by rerun). `log` elaborates to `Real.log` and no
`ArithmeticFunction` logarithm appears in the printed terms (confirmed). `Ω`
counts multiplicity (confirmed at the source). The ground-set, quantifier-order,
small-argument and vacuity attacks fail for the reasons the report gives
(confirmed).

**The grader's own attack: can item 5 hold with $b_r$ at its default, and is
the strong forbidden configuration live?** The report derives the finiteness
of $b_r$ from items 3 and 5 together. The grader asked whether item 5 alone
could be true while `optimalBase r` takes the default $0$, which would leave
items 2, 4 and 5 about the wrong constant if item 3 were dropped or weakened.
The attack fails. When $k=1$ every member is prime, and any $r$ primes are a
forbidden configuration with $d=1$, so every admissible set has fewer than $r$
members with no hypothesis at all; $\{2,3\}$ is admissible; so
`strongExtremal r 1` is a true maximum of at least $2$, and item 5 at $k=1$
would give $2\le1$ if `optimalBase r` were $0$. Item 5 alone therefore entails
that $b_r$ is finite. The family of $r-1$ singletons shows further that
$b_r\ge r-1\ge2$. The same argument shows that the coprime-quotient condition
is not vacuous in either direction: it forbids every $r$ primes and admits
$\{2,3\}$.

The grader's file,
`library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/statement_fidelity/util/grader_item5_finiteness.lean`,
imports `Challenge` and proves four theorems, taking item 5 as an explicit
hypothesis where it is used, so no `sorry` of `Challenge.lean` enters a proof:
`strong_one_card_lt` (with $k=1$, every admissible set has fewer than $r$
members, unconditionally), `bddAbove_of_item_5` (for $r\ge3$, item 5 implies
that `baseCandidates r` is bounded above), `sub_one_mem_baseCandidates` (for
$r\ge1$, $r-1$ is a base candidate) and `sub_one_le_optimalBase_of_item_5`
(for $r\ge3$, item 5 implies $r-1\le$ `optimalBase r`). Compiled with the
command under "Subject and independence", it exited with status 0, printed no
error or warning, and printed for each of the four theorems that it depends on
`[propext, Classical.choice, Quot.sound]`.

**Scope.** The Statement fixes $r\ge3$ and asks for an estimate of $f_r(N)$;
its words name no target. The subject shows what Erdős conjectured and
expected: that his lower bound $\exp(c\log N/\log\log N)$ gives the right
order, so that $f_r(N)<\exp(c'\log N/\log\log N)$ (1964 display (7), 1969
display (11), the 1970 remark, and 1973 conjecture (4.1) for $r=3$), and that
the limit (8) of $\log f_r(N)\cdot\log\log N/\log N$ "[v]ery likely" exists.
An order of magnitude is a definite answer under `docs/anatomy.md` "Problems
and claims", and the subject shows that this is the estimate Erdős sought, so
the question is not an estimate with no target; the open-ended class the
reviewer raised does not apply. The targets give both: item 1 is the
conjectured upper bound for every $r\ge3$, and item 2 proves the limit exists
and equals $\log b_r$ with $r-1\le b_r<\infty$, so the conjectured order holds
from both sides. What they leave open is the value of $b_r$, and with it
$f_r(N)$ beyond a factor $N^{o(1)/\log\log N}$; the Covers paragraph says so
in its last sentence. The answer is **in full**, and no sentence of the Covers
paragraph needs a change.

### The finding the page reports

A graded fresh-context review found that the five Lean targets state the Claim
paragraph faithfully, that together they entail that $b_r$ is finite, and that
every asserting sentence of the Covers paragraph is true of them. The Statement
asks for an estimate of $f_r(N)$, and the targets give the estimate Erdős
conjectured, the upper bound of the order of his lower bound, together with
the limit of $\log f_r(N)\cdot\log\log N/\log N$ whose existence he expected,
so the claim answers the question in full. They do not give the value of
$b_r$.

## Rulings on the report's findings and limits

**Findings.**

- Row 1 (definitions and the finiteness of $b_r$), faithful, with finiteness
  entailed by items 3 and 5: **upheld**; the grader adds that item 5 alone
  entails it.
- Rows 2 to 6 (items 1 to 5), faithful: **upheld**, each.
- C1 to C7, each holds: **upheld**, each. C3's reading of display (8) as a
  question is fair. C5's remark that item 3's constant "can be taken as
  $1+b_r$ (T5)" needs item 3 as well, to make `strongExtremal r k` a true
  maximum; the conclusion stands because item 3 is a target.
- "No sentence of the Claim or Covers paragraph needs a change": **upheld**.
- Scope, in full: **upheld**; the rules point the reviewer referred is ruled
  under "Scope" above.
- Checklist and shared-mode verdicts: **upheld**; no failure mode is present.
- Verdict, **refutation-failed**: **upheld**.

**Limitations.**

- The proofs, build, kernel check and Comparator run were not reviewed, and
  the comparison reads compiled modules: **correct and properly scoped**; these
  belong to the mechanical record.
- The finiteness of $b_r$, and through it the reading of items 2, 4 and 5,
  rests on items 3 and 5 being theorems: **correct**, and narrower than stated,
  since item 5 alone suffices. For fidelity the point is settled without it:
  the conjunction of the targets is equivalent to the claim, so whether they
  are theorems is a question of the proofs, not of what they state.
- The Covers paragraph's account of Erdős's papers was judged against the
  subject only: **correct**, as the assignment requires.
- The value of $b_r$ was not examined: **correct**; it is not claimed.
- The exposures are for the grader: **ruled**, all immaterial.

## Disagreements with the report

- The report does not disclose D2, the assignment's misdescription of items 1
  and 3 as stated in terms of $b_r$. Immaterial.
- Item 5 alone entails that $b_r$ is finite; the report uses items 3 and 5.
  This strengthens the report's finding and does not change it.
- C5's parenthetical attributes the choice $c_r=1+b_r$ to item 5 alone; it
  needs item 3 too. A wording point in the report, not in the claim.

There is no disagreement on any row, any Covers sentence, the scope or the
verdict.

## Grade

**Pass.** The assignment meets the seven items and the exclusions, apart from
the harmless defects D1 to D3; the subject is its pages' text unchanged; every
part of the report contract is present and does what it asks; the reviewer's
independence holds and each exposure is immaterial.

**Verdict accepted: refutation-failed**, in the meaning section 4.6 of the
assignment gives it: every target states its part of the claim faithfully,
and the Covers paragraph survives attack.

The grade calls for no change to any page. The verdict holds for the claim
page as it stands at the freeze time.

## Accepted judgment

This grade accepts that the five target statements of `Challenge.lean`, with
the definitions they reach, state what the claim page's Claim paragraph says:
the definitions of $f_r(N)$, $S_r(m)$, $b_r$ and $H_r(k)$, items 1 to 5, and,
through their conjunction, the finiteness of $b_r$. It accepts that the five
theorems `Solution.lean` states elaborate to the same statements over the same
definitions, that each asserting sentence of the Covers paragraph is true of
the targets, and that the targets answer the problem's Statement in full, in
the sense the Covers paragraph states.

It does not cover whether the proofs are correct, whether the tree builds, its
kernel replay, its axioms or its Comparator run, which are the mechanical
record's subject; the vendored sunflower theorem; whether the result is new or
whose it is; Erdős's papers themselves, which were judged only through the
subject's account of them; or the value of $b_r$. It accepts no written proof
and asserts no numerical tier.
