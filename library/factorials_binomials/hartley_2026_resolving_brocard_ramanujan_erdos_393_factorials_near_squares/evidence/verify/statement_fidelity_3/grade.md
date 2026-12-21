---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_3/grade
title: "Grade of the statement review for Problem 373"
desc: |
  Pass for the statement-fidelity report on the two Problem 373 targets, with
  the verdict refutation-failed accepted, the scope found partial and one
  correction of wording required.
created: 2026-12-20T04:46:00Z
updated: 2026-12-20T04:46:00Z
---

# Grade of the statement review for Problem 373

***

## Subject and independence

I am the independent grader for this one report. I examined it on 2026-12-20 UTC. I started in a fresh, isolated context with only the grading commission. I had no part in writing the pages, the Lean development, the assignment, the extraction or the report. I had seen none of the working contexts in which they were made. I am distinct from the authors, preparer and statement reviewer.

I graded the following report in full. The support directory contained no files.

- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_3/review.md`
- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_3/util/`

I read the commission for the reviewer and both files of the subject frozen at 2026-12-20T03:57:58Z.

- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity_3/assignment.md`
- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity_3/mathematical_subject.md`
- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity/Challenge.lean`

I read `docs/verification.md` in full. In `docs/anatomy.md` I read “Tiers” and “Problems and claims”. In `docs/lean_authoring.md` I read “Statement fidelity and data discipline” and “Statement fidelity and validation”. I could also read the three original pages solely to check the cut, and the designated package and Lean core sources to test the readings. I did both. The paths are given below.

In comparing the pages I saw status, standing, assessment and review text withheld from the reviewer. This included the pages' own readings of the targets, accounts of mechanical checks and other work on the problem. I used none of it to judge the report. I followed no links and saw no other review or mechanical record. I did no outside research, contacted no one and ran neither Git nor Lean. I used no support program.

## The assignment

The assignment meets the substantive requirements. I find one unnecessary disclosure in the cut, ruled on below. The reviewer reported no assignment defect.

1. The charge demands a refutation attempt in both directions. It explicitly invites attacks on vacuity, conventions and coverage.
2. The extracts control the comparison. The four rows correctly pair the two Claim bullets with the two named types, ask separately about the library wording and put only the finiteness type forward for the whole two-factor case. They leave open whether the pairs match. The questions flag the missing lower bound and ask about existence without giving either answer. The scope label is itself under test. Neither the statements nor their consequences consume a native claim.
3. The assignment gives paths, a freeze time, the external revision and toolchain, and the source of the dependency pins. The preserved files identify the corpus text. No working checkout, proof or prior assessment was needed to interpret the targets. The mechanical summary states what to assume. It supplies no judgment of fidelity.
4. I compared sections 4.1 through 4.4 with the corresponding rule texts. The contract and both checklists are complete. Sections 4.5 and 4.6 give the fidelity standard and the meanings of the verdicts for this assignment.
5. Section 5 specifies a durable home and requires the independent reasoning, sources and any code with rerun instructions.
6. Section 6 correctly leaves no ledger standing to check. The paper's proof dependencies do not enter either type or the comparison.
7. This is one claim with two targets. No batch computation or reliance on a repeated review is proposed. The directory ordinal alone does not establish a second cycle.

## The subject

I compared the following line ranges byte for byte. Each comparison was equal, including the links and mathematical notation.

| Page | Page lines | Lines in `mathematical_subject.md` |
| --- | --- | --- |
| `wiki/problems/factorials_binomials/E0373/_index.md` | 24 to 31, Statement | 7 to 14 |
| `wiki/problems/factorials_binomials/E0373/claims/2026_12_18_hartley.md` | 34 to 54, Claim | 18 to 38 |
| Same claim page | 55 to 58, Covers | 39 to 42 |
| `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7.md` | 15 to 32, Statement through the attribution | 46 to 63 |

The result page's source and read-status notes did not travel. The omitted proof pointers, dependencies and summaries add no condition, exception or conclusion to the two results. The scope field agrees with the label supplied for examination. No needed statement text is missing. No standing, assessment or review sentence traveled.

I cannot compare `Challenge.lean` with the external tree. I used the supplied package sources and Lean `v4.35.0-rc2` core sources. The report and this grade rest on the two assumptions of section 2.

1. The supplied file is the external `palomar/Challenge.lean` at the revision identified in section 3.2.
2. The theorems proved in that tree's `Solution.lean` have the types in `Challenge.lean`, with every definition reached by those types identical in both.

## The reviewer's independence

The reviewer records a fresh isolated commission, no authorship, collaboration, prior use or access to the authors' work context, and no outside communication. The record distinguishes permission from actual reading. It identifies the unchanged extracts, rule sections, source files and depth of inspection. The reviewer reports no excluded exposure. The incidental hit on `normalizeField` in `Lean/Elab/StructInst.lean` was within the permitted source search. It concerns structure construction. It supplies no premise or attack.

I applied the content test also to the material supplied with the assignment.

- The Claim paragraph does give a mathematical outline of why the corollaries might hold. It is part of the text being interpreted. In particular, the reviewer had to separate the two uses of $k$ and decide whether the bounds were hypotheses, conclusions or proof context. The report explicitly discusses those comparisons as coming from the outline. They are not independent evidence for the corollaries. I allow this passage as mathematical context. It supplies no argument for why the Lean statements should match. There is no private plan, advocacy or sibling verdict.
- The last sentence of the library extract about priority and another route to the full problem should have been left out as unrelated approach information. I rule the exposure immaterial. The report imports no attribution, result or method from it. The exclusion of priority already appears in the assignment. The failure of a simple grouping is tested by direct multiplication. No attack or relaxation of the charge follows from the other route.
- The comments and sixteen other theorem headers accompany the intact Lean file. The reviewer distinguishes the two relevant comments from the types and attacks one of them. Neither the module's proof description nor the mechanical assumptions supply an answer to the match. I see no sign of guidance from an excluded verdict.

The reviewer identifies the full library extract and expressly sets aside its priority claim. That records what was received, even though the reviewer classified the whole assigned extract as permitted. The unnecessary attribution does not require a new reviewer. The filing index and standing record should disclose that exposure and this ruling.

## The report contract

Every required part is substantive.

- Subject and independence give the role, dates, paths, version, conventions, exclusions and actual reading. Restatement unfolds both types before comparing them. No local definition needs further expansion.
- All ten Erdős items have reasoned dispositions. The report checks quantifiers, circularity, model changes, finite and statistical inference, uniformity, extrema, composition, computation, reproduction and source fidelity. It explains the absence of an extremum, a numerical procedure or a rerun claim. It checks the occurrence separately. All seven shared modes and all twelve named patterns are marked individually, including the inapplicable gate, harness and quotation checks.
- The three weakest steps are rederived by inverse maps, exclusion of unit factorials and the two inclusions for a singleton. The strongest attack gives two precise counterexamples to a possible misreading and tests both against the type.
- The Premises section distinguishes the two assumptions, the absence of consumed ledger rows and the inspected library interfaces. The verdict is written in full with limits. The four rows, five questions and both Covers sentences each get a finding. The report quotes the first Covers sentence and offers exact wording. The checks are mathematical. No computational evidence or rerun instruction is missing.

## The findings, tested

### Source checks

The supplied module imports Mathlib alone. Neither type uses `SpreadProduct`, `IsWindow` or `f393`. In particular, no default infimum can affect the result. I gave no evidential weight to the `sorry` placeholders.

I checked the following definitions, instances, notation and relevant elaborator branches in the supplied sources. I checked the cited lemma statements at their uses. I took no mathematical reading needed for the verdict solely on the reviewer's word. I did not audit library proofs or independently verify the dependency pins.

- In `mathlib/Mathlib/Data/Nat/Notation.lean`, `ℕ` expands to `Nat`. In `mathlib/Mathlib/Data/Nat/Factorial/Basic.lean`, `Nat.factorial` starts at one and multiplies by the successor at each step. I checked `factorial_zero`, `factorial_succ`, `factorial_one`, `factorial_two`, `factorial_pos`, `factorial_eq_one` and the positive lower input required by `factorial_lt`.
- In `Init/Prelude.lean` I checked `Nat`, the natural instances for numerals, order and arithmetic, `Nat.le`, `Nat.lt`, `Nat.add`, `Nat.mul`, `Nat.sub` and `Nat.pred`. I also checked `Prod`, `Eq`, `And`, `Membership`, `Subtype`, `Nonempty` and `Fin`. In `Init/Notation.lean` products and conjunctions associate right. Arithmetic binds tighter than equality and order, which bind tighter than conjunction. The equalities use `Eq`. I checked `Nat.mul_comm`, `Nat.mul_assoc` and `Nat.one_mul` in `Init/Data/Nat/Basic.lean`.
- `Lean/Parser/Term/Basic.lean` and `Lean/Elab/Binders.lean` distinguish implicit and explicit binders. `elabHeaders` in `Lean/Elab/MutualDef.lean` closes the type with `mkForallFVars'`. In `Lean/Meta/ForEachExpr.lean` and `Lean/Meta/Basic.lean` this calls `mkForallFVars` with `usedOnly` false. Even hypotheses whose proof names never recur are retained.
- I traced `proj` in `Lean/Parser/Term.lean` and `elabProj`, `elabAppFn`, the field resolution and argument insertion in `Lean/Elab/App.lean`. `resolveLValAux` looks up field number $i$ at index $i-1$. Named lookup on these receivers gives `Nat.factorial` and `Set.Finite`. In `Lean/Elab/BuiltinTerm.lean`, `elabNumLit` uses `OfNat.ofNat`. In `Lean/Elab/Extra.lean`, `elabBinRelCore`, `analyze` and `applyCoe` see natural operands throughout. The numerals take natural values. The homogeneous addition and multiplication instances apply. There is no competing numeric domain.
- The receiver of `.Finite` goes through `elabTerm` with no expected type. The typed binder is admitted by `extBinder` in `batteries/Batteries/Util/ExtendedBinder.lean`. In `mathlib/Mathlib/Data/Set/Defs.lean`, `elabSetBuilder` uses `Set.ofPred`. Membership via `Set.Mem` applies the predicate. I checked the alternatives in `mathlib/Mathlib/Data/Fintype/Defs.lean`, `mathlib/Mathlib/Data/Finset/Filter.lean` and `mathlib/Mathlib/Order/Interval/Finset/Defs.lean`. `knownToBeFinsetNotSet none` returns false. The binder has neither a membership test nor an interval comparison. No `Finset` or finite ambient enumeration is presumed.
- `Init/Coe.lean` and `mathlib/Mathlib/Data/Set/CoeSort.lean` give the coercion through `Set.Elem`. In `mathlib/Mathlib/Basic/Finite/Defs.lean`, `Set.Finite` applies `Finite` to the membership subtype. `Finite.intro`, `finite_iff_exists_equiv_fin`, `Set.finite_coe_iff` and `Equiv.finite_iff` support exactly the interpretation and transfer used. `Equiv` in `mathlib/Mathlib/Logic/Equiv/Defs.lean` has inverse maps in both directions as in `Init/Data/Function.lean`. In `Init/Core.lean` and `Init/Data/Fin/Lemmas.lean`, `proof_irrel`, `Subtype.ext` and `Fin.ext` exclude extra elements from proof choices. I also confirmed the forwarding import in `mathlib/Mathlib/Data/Finite/Defs.lean` and the alternative `Set.finite_def` in `mathlib/Mathlib/Data/Set/Finite/Basic.lean`.

### Corollary 8.7 and the two-factor problem

Lines 117 to 119 of `Challenge.lean` give `BrocardErdos.factorial_mul_factorial_finite`. For $p=(a,(b,c))$, the projections `p.1`, `p.2.1` and `p.2.2` are $a,b,c$ respectively. The predicate is exactly

$$
2\le a \ \land\ a\le b \ \land\ b+2\le c \ \land\ a!\,b!=c!.
$$

One natural $m$ indexes the entire solution subtype by a bijection with the naturals below $m$. No variable is fixed outside that assertion. Zero is possible for $m$ in the definition, but the witness below rules it out here. No particular $m$ or coordinate bound is given.

The least possible $c$ from the inequalities is four. Thus even natural subtraction in the prose would not add cases at $c<2$, since it would force $b=0$. The integer and natural ranges coincide. The inverse maps $(a,b,c)\mapsto(c,b,a)$ and $(n,a_1,a_2)\mapsto(a_2,a_1,n)$ preserve the equation by commutativity. They preserve ties. Discreteness gives $n-1>a_1$ exactly when $n\ge a_1+2$. A change to $n-1\ge a_1$ would admit infinitely many triples $(t,t!-1,t!)$ for $t\ge3$, since $(t!)!=t!\,(t!-1)!$. The actual test rejects all of them. I confirm rows 1 and 4 and the finiteness part of row 3.

### Corollary E and existence

Lines 110 to 112 give `BrocardErdos.factorial_mul_factorial_near`. For all naturals $a,b,c$, the four hypotheses are $a\le b$, $b+2\le c$, $c\le b+4$ and $a!\,b!=c!$. The conclusion requires all three equalities $a=6$, $b=7$, $c=10$. The gap can be two, three or four. At $a=b=2$ the allowed $c$ from order and gap alone are precisely $4,5,6$.

Since $0!=1!=1$ and $2!=2$, only zero and one have unit factorial. Even if $b=0$, the factors from $b+1$ to $c$ include $b+2\ge2$ and all are positive. Thus $c!>b!$. This excludes $a=0$ and $a=1$, hence also $b\le1$. The target's extra implication at zero is true because its hypotheses are impossible. Restriction and this case split give equivalence with the Claim bullet and with the problem's lower bound.

The comment at line 109 would admit $(0,0,0)$ and $(0,0,1)$ if its subtraction were truncated. Both products are one, both upper gap tests pass and both conclusions fail. These exhaust the discrepancy since $c<2$ would force $a=b=0$. Ordinary subtraction in the comment is sound. Neither target subtracts. The comment at lines 115 and 116 is safe under either convention.

The type and the Claim bullet give a necessary condition. The library and Covers also assert occurrence. For the missing inclusion, $2\le6\le7$, $9\le10\le11$ and

$$
6!\,7!=720\cdot5040=3628800=10!.
$$

Thus the solution set in that range is exactly the singleton. This direct check supplies the existence clause independently of the implication. It also rules out vacuity of either solution range. I confirm row 2 and the remaining part of row 3. The distinction is real, but there is no unmet mathematical condition.

The outline reuses $k$ for the gap. Write $d=c-b$ for that length. Cancellation gives $a!=(b+1)\cdots c$, so $b<c\le a!$. If $d\ge a$, the first $a$ terms alone exceed $a!$. Otherwise $b+j\ge2j$ for $1\le j\le d$, so $2^d d!\le a!\le d!\,a^{a-d}$. This gives $d\le(a-d)\log_2 a$. With the outline's eventual bound it would imply $a<3(1+\log_2 a)\log_2 a$, impossible for all sufficiently large $a$. Also $x(x+1)(x+2)(x+3)+1=(x(x+3)+1)^2$. These checks confirm the report's conditional algebra. No spread estimate, window definition or list is a premise of the fidelity finding.

## The limit of reading

No unresolved elaboration choice affects the verdict. In particular, the type of the set builder, the receiver of each projection, the order of the binders and the arithmetic instances are settled by the sources. No further check is needed to decide the correspondence. An independent check of the actual elaborated types would print both fully qualified declarations with `pp.all` enabled under the pinned imports and inspect the binders, projections, instances and application of `Set.Finite`. I did not run it. Such a printout would not establish either mechanical assumption.

## Scope

My accepted judgment is **partial**. The claim page records the scope accurately. The targets establish finiteness for all solutions with $k=2$, without an explicit global bound. With the witness above, the unique solution with $n-a_1\le4$ is $(n,a_1,a_2)=(10,7,6)$. Its gap is three. They do not claim uniqueness at larger gaps. A single factor, if allowed, cannot work because $n\ge a_1+2$ and $a_1\ge2$. The displayed order requires a first factor.

Neither target handles arbitrary solutions with $k\ge3$ or finiteness across varying lengths. I checked the report's example $9!=7!\,3!\,3!\,2!$ by $8\cdot9=6\cdot6\cdot2$. An admissible grouping has to leave $7!$ alone, and $4!<72<5!$. This refutes the simple regrouping argument. It makes no assertion about every possible reduction. The second Covers sentence accurately describes the direct scope. The problem's full Statement remains beyond these targets.

## Page corrections

I require one clarification on `wiki/problems/factorials_binomials/E0373/claims/2026_12_18_hartley.md`. The first Covers sentence (lines 55 to 57, ending with “the one solution with $n-a_1\le4$”) compresses the theorem and the independent existence check. For a record of what the formal statements cover, I adopt the reviewer's exact replacement.

> For $k=2$, all solutions of $n!=a_1!\,a_2!$ with $n-1>a_1\ge a_2\ge2$ form a finite set. No explicit bound is given. If $n-a_1\le4$, the solution must be $(n,a_1,a_2)=(10,7,6)$. This triple works since $8\cdot9\cdot10=6!$.

My verdict holds once this exact correction is made and disclosed. No second review is needed. It records the two steps already checked and changes neither Claim bullet nor the scope. Keep the Covers label and the second sentence. The result page states the mathematical classification, which the implication and witness support. It need not weaken that statement. No other reviewed sentence requires correction.

## Grade

**pass**. I accept **refutation-failed** for statement fidelity and partial scope. The contract is complete and independence stands. The wider quantifier at zero, the possible misreading of a comment and the separately verified witness leave no counterexample or unresolved step in this comparison.

This judgment concerns only the two frozen types under the two explicit assumptions. It does not verify the archive, build, replay, proof terms, paper, priority, other targets or public acceptance. It confers no numerical tier.
