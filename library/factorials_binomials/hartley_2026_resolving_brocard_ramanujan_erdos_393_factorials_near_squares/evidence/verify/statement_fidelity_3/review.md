---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_3/review
title: "Statement fidelity of the two factorial results for Erdős Problem 373"
desc: |
  The reviewer's report of 2026-12-20 on whether two Lean targets of
  Hartley's tree say what the claim page, the problem page and the card's
  result page say for Corollaries 8.7 and E on Problem 373: verdict
  refutation-failed, both targets found faithful, and the scope found
  partial.
created: 2026-12-20T04:46:00Z
updated: 2026-12-20T04:46:00Z
---

# Statement fidelity of the two factorial results for Erdős Problem 373

***

## Subject and independence

I am the independent statement reviewer, charged to refute the match. I examined the sources on 2026-12-20 UTC. I started in a fresh, isolated context with this commission. I had no part in writing the problem page, the claim, the library card or the Lean development. I had neither seen the authors' working context nor built on their work. I do not grade this report.

The subject was frozen at 2026-12-20T03:57:58Z. I read these two supplied files in full, as frozen. I left them unchanged.

- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity_3/mathematical_subject.md`
- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity/Challenge.lean`

The first file supplies the following extracts. I read them only there.

- The Statement from `wiki/problems/factorials_binomials/E0373/_index.md`.
- Claim and Covers from `wiki/problems/factorials_binomials/E0373/claims/2026_12_18_hartley.md`.
- The Statement from `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7.md`.

The external source is `jon-hartley/brocard-ramanujan-erdos393` at commit `d2b5a0b45561d0caf55f986a0fe3ad4dd3765498`. The version is Lean `v4.35.0-rc2` with Mathlib and its dependencies at the revisions pinned by that tree's manifest. My sole external project text was the supplied copy of `palomar/Challenge.lean`.

I compare the two theorem types with Corollaries 8.7 and E and with the recorded partial scope. I use ordinary integer inequalities in the prose. I check the natural number interpretation separately. My independent checks below use an inverse map of solution sets, a boundary argument and a direct evaluation of the claimed solution. All reasoning is here. There is no support program or rerun step.

### Reading and isolation

In addition to the two files above, I was allowed and read the following material.

- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity_3/assignment.md` in full, first.
- `docs/verification.md` in full.
- Only “Tiers” and “Problems and claims” in `docs/anatomy.md`.
- Only “Statement fidelity and data discipline” and “Statement fidelity and validation” in `docs/lean_authoring.md`.
- Relevant pinned package and Lean sources. The file list, declarations and reading depth are under Premises.

I received no excluded material or outside communication. I followed no links. I made no network or history search and contacted no one. I saw no other reviews, standing text, ledger, live subject pages, preprint, project proofs, project configuration or mechanical record. I ran no Lean or build. The scope label comes from the assignment.

## Restatement

### The two types before comparison

Neither type uses a local mathematical definition. In particular, `BrocardErdos.SpreadProduct`, `BrocardErdos.IsWindow` and `BrocardErdos.f393` do not occur in them. The module opens several namespaces. This introduces no extra parameter or hypothesis.

Here $\mathbb N$ starts at zero. The numerals have their ordinary natural values. Addition and multiplication are exact natural operations. The order $\le$ includes equality. The sign $=$ denotes propositional equality. Conjunction requires every conjunct. A natural number's `.factorial` is `Nat.factorial`, given by

$$
0!=1,\qquad (t+1)!=(t+1)t!.
$$

**Finiteness.** In `BrocardErdos.factorial_mul_factorial_finite` (lines 117 to 119), the product type is $\mathbb N\times(\mathbb N\times\mathbb N)$. Write $p=(a,(b,c))$. The fields `p.1`, `p.2.1` and `p.2.2` select $a,b,c$ in that order. The typed builder forms a `Set` via `Set.ofPred`. Membership tests exactly four conditions.

1. $a$ is at least two.
2. $a$ is at most $b$.
3. $b+2$ is at most $c$.
4. $a!\,b!=c!$.

Call this set $S$. The final `.Finite` is `Set.Finite S`. This applies `Finite` to `Set.Elem S`, the subtype of triples with a proof of membership. Equal triples give equal subtype elements regardless of the proof. Finiteness means there is some natural $m$ and a bijection from those elements to `Fin m`, the naturals $i<m$. Thus there are only finitely many such triples in total. No cardinality, list or bound on the coordinates is supplied. Finiteness alone would allow the empty set.

**Small gap.** In `BrocardErdos.factorial_mul_factorial_near` (lines 110 to 112), the three implicit arguments are universally quantified naturals. The four further arguments are hypotheses. For every $a,b,c$ with $a\le b$ (`hab`), $b+2\le c$ (`hbc`), $c\le b+4$ (`hc4`) and $a!\,b!=c!$ (`he`), the conclusion is $a=6$ and $b=7$ and $c=10$. There is no lower bound on $a$ beyond its type. There is no converse or existence clause.

### The claim in words

Take integers $a,b,c$ with $1\le a\le b\le c-2$. The equation is $a!\,b!=c!$. Among these triples, only finitely many with $a\ge2$ solve it. Among all of them with $c-b\le4$, every solution must be $(6,7,10)$. Covers applies the results to exactly two factors. It gives no explicit bound for the whole set and identifies the unique solution in the small gap range. It leaves the general problem unsettled.

## Weakest steps

### 1. Recover the strict inequality and the order of factors

For integers, $b\le c-2$ is equivalent to $b+2\le c$. Every triple in the first prose range has $c\ge4$, and every entry is natural. In the other direction the Lean conditions imply those same integer bounds. Even truncated $c-2$ could not admit $c<2$ here, since then $b\ge2$ could not be at most zero.

Send $(a,b,c)$ to $(n,a_1,a_2)=(c,b,a)$. Then

$$
n-1>a_1\iff n-1\ge a_1+1\iff n\ge a_1+2.
$$

The first equivalence uses discreteness. Swapping the two factors and reversing the equality gives $n!=a_1!\,a_2!$. Conversely $(n,a_1,a_2)\mapsto(a_2,a_1,n)$ recovers all four conditions. The two maps undo each other even if $a_1=a_2$. Composing either map with a bijection to a finite index set transports finiteness in both directions.

As a test, weakening the strict inequality to $n-1\ge a_1$ would admit the whole family $a\ge3$, $c=a!$, $b=c-1$. Indeed $b\ge a$ and $c!=c\,b!=a!\,b!$. Both actual formulations exclude this family.

### 2. Test every unit factorial

The recurrence gives $0!=1!=1$, then $2!=2$. Every further step multiplies by an integer greater than one. Thus precisely 0 and 1 have factorial one. The finite set excludes both at every coordinate.

In the small gap theorem $c\ge b+2$. Consequently

$$
c!=b!\prod_{j=1}^{c-b}(b+j)>b!.
$$

There are at least two factors after $b!$. Each is positive and $b+2\ge2$, even at $b=0$. Also $b!>0$. At $a=0$ the target would force $0=6$ along with the other equalities if the hypotheses held. But the equation would give $c!=b!$, a contradiction. The same argument excludes $a=1$. If $b\le1$, then $a\le1$ too. The third factorial cannot be one.

Restricting the Lean implication to $a\ge1$ gives the claim. Conversely, use the claim there and the contradiction at zero in the remaining case. Lean makes a formally stronger demand by dropping a hypothesis. It adds no mathematical strength here. The two implications are equivalent. The same reasoning permits the problem's $a\ge2$.

### 3. Separate uniqueness from existence

Since $b+2\le c$, the difference $c-b$ is exact. The upper inequality $c\le b+4$ says precisely $c-b\le4$. Both endpoints 2 and 4 are included. For example, at $a=b=2$ the order and gap tests alone accept $c=4,5,6$ and reject $c=3,7$.

Let $T$ be the solutions in the library's Corollary E range. The implication gives $T\subseteq\{(6,7,10)\}$. To test the missing inclusion, $1\le6\le7$, $7+2\le10\le7+4$, and

$$
10!=7!\,(8\cdot9\cdot10)=7!\cdot720=7!\,6!.
$$

This proves membership directly from the definitions. It also witnesses $S\ne\varnothing$ and shows that the near hypotheses can hold together. Hence $T=\{(6,7,10)\}$. Conversely this equality implies the claim's conditional. No search over other triples enters the witness check.

## Strongest attack

I tried to make the missing lower bound fatal by reading the Corollary E docstring (line 109) as natural number code. Its $b\le c-2$ would then allow $(0,0,0)$ and $(0,0,1)$. In both, truncated $c-2$ is zero. The upper gap test holds and both sides of the equation are one. Neither triple has the stated conclusion. These exhaust the possible extra cases with $c<2$, since then $a\le b\le0$.

This breaks that reading of the comment. The theorem actually tests $b+2\le c$, false for both triples. The comment is accurate with ordinary subtraction and “only for” as a necessary condition. As Lean arithmetic its lower gap test would be weaker and its implication would claim too much. The Corollary 8.7 comment (lines 115 and 116) is accurate under either reading by step 1. Neither comment asserts existence. The module's discussion of windows and proof dependencies adds no clause to either type.

## Findings on the claim

### The four rows of section 2

| Row | Finding |
| --- | --- |
| 1. Corollary 8.7 | Faithful. The target asserts finiteness of exactly the integer solution triples in the stated range. It gives no explicit bound. |
| 2. Corollary E | Faithful as an implication. The near target includes $a=0$ in its quantifiers. That case is vacuous. Neither the target nor the Claim bullet asserts existence. |
| 3. Both library statements | Corollary 8.7 (p. 16) matches directly. Corollary E (p. 3) says “the only solution”. That includes existence. The type gives necessity alone. Step 3 supplies the entire extra clause by evaluating the named triple. The mathematical content agrees, with this difference in what is explicit. |
| 4. Problem 373 for $k=2$ | Faithful in both directions. The inverse maps of step 1 preserve the full solution sets, including ties. |

### The five questions of section 2

1. **Set of triples.** All four membership tests in the restatement agree. Finiteness is for one set over all three coordinates. There is no fixed parameter or finite search range.
2. **Two factors.** The larger argument is $b=a_1$, the smaller $a=a_2$, and $c=n$. The strict inequality requires a minimum gap of two. The finiteness assertions coincide.
3. **Corollary E.** Both gap tests, the weak order, the equation and all three conclusion coordinates agree. The extra universal case at zero gives no stronger restriction on solutions. Existence needs the direct check in step 3.
4. **Factorial.** Both unit inputs give one. Step 2 excludes them from every solution in question.
5. **Whole statement.** Each type expresses its Claim bullet, up to the proved equivalences. No asymptotic exception, conjectural premise or further size condition occurs in either type.

The claim's introduction identifies two results on the two-factor equation. Both appear in the supplied library extract. The Claim paragraph uses $k$ again for the gap. Write $d=c-b$ to keep it separate from the number of factorials. Cancelling the positive $b!$ gives $a!=(b+1)\cdots c$, a product of $d$ consecutive integers. The two-factor problem does not impose $d=2$.

The comparisons $d<a$ and $d\le(a-d)\log_2 a$, the eventual spread bound and the lists describe a route to the results. They are neither hypotheses nor conclusions of these types. Adding $a-d$ to the second comparison gives $a\le(a-d)(1+\log_2 a)$. The outline's $a-d<3\log_2 a$ would then give $a<3(1+\log_2 a)\log_2 a$ for large $a$. This would bound $a$ since the right side grows more slowly than $a$. The outline supplies no starting threshold. Also $b<c\le a!$ by the product.

For E the lengths are 2, 3 and 4. A product of four fits the square case since $x(x+1)(x+2)(x+3)=(x(x+3)+1)^2-1$. I do not infer how the proofs were obtained from the types. The claims about the paper's method, threshold and priority are outside this comparison.

### Covers and scope

**First sentence, as supplied.**

> The case $k=2$ of the problem, $n!=a_1!\,a_2!$ with
> $n-1>a_1\ge a_2\ge2$: finiteness of all its solutions, with no explicit bound
> on them, and the one solution with $n-a_1\le4$.

Correct as a description of mathematical coverage. The finiteness result assumes no upper limit on the gap. A finite set admits a bound, but the type gives no number for it. The ceiling four belongs only to E. In these coordinates the unique small gap solution is $(n,a_1,a_2)=(10,7,6)$, with gap three. The sentence compresses the necessity statement and the direct check. The following replacement makes their roles explicit.

> For $k=2$, all solutions of $n!=a_1!\,a_2!$ with $n-1>a_1\ge a_2\ge2$ form a finite set. No explicit bound is given. If $n-a_1\le4$, the solution must be $(n,a_1,a_2)=(10,7,6)$. This triple works since $8\cdot9\cdot10=6!$.

**Second sentence, as supplied.**

> It says nothing about three or more factorials on the right, so it does not settle the problem.

Correct about the range of the two statements. Neither quantifies over a third factor. One cannot simply group the remaining factorials into one factorial. For instance, $9!=7!\,3!\,3!\,2!$ since $8\cdot9=6\cdot6\cdot2$. The strict inequality $8>a_1$ allows at most $7!$ as a factor. So $7!$ must stand alone in any such grouping. The other three factors give $72$, strictly between $4!$ and $5!$. Thus even regrouping this solution into two allowed factorials fails. Special substitutions in individual cases would give no general reduction.

**Scope.** The targets give exactly the stated coverage in Problem 373, with the witness calculation above. The wider domain in E adds no solutions. **Partial** is accurate. If one factor is allowed, $n\ge a_1+2$ already gives $n!>a_1!$. There is no empty product in the displayed problem. These targets leave finiteness for $k\ge3$ untreated, both for individual such lengths and for their union if length varies. No claim about the status of the problem from other work follows.

## Checklist

The findings concern the statement comparison and its mathematical justifications. They do not assess the excluded proofs.

### Erdős checklist

| Item | Verdict and reason |
| --- | --- |
| Quantifiers and scope | Matches. All triples are covered in each range. Steps 1 to 3 check strictness, ties, both endpoints, zero and existence. No limit qualifier occurs. |
| Circularity | Clear. The maps, unit exclusion and witness use elementary arithmetic. None assumes the finiteness or classification being compared. |
| Model and convention changes | Clear. Positivity recovers the integer domain. The actual additive inequalities avoid the truncation counterexamples. |
| Finite and statistical overreach | Clear. One calculation proves one membership. No sampling, averaging or extrapolation supports a universal statement. |
| Uniformity | Matches. Finiteness is joint in $a,b,c$. The constants 2 and 4 are fixed. There is no bound across factor counts or exchange of limits or sums. |
| Extremal conclusions | No extremum or sharpness is claimed. The asserted occurrence is checked in the actual coordinates and gap. |
| Consequences and composition | Clear. Both Covers sentences were tested separately. The conditional and the direct witness give precisely the singleton. |
| Computation | No program, numerical enclosure, iteration cap or exit status applies. The integer equalities are displayed in full where needed. |
| Reproduction | Inapplicable. The subject has no rerun or coverage claim for this comparison. No cached result supplies a mathematical step. |
| Source and verdict fidelity | Matches the supplied extracts, with the explicit existence distinction in row 3. No prior ruling or paper proof is attributed to the theorem types. |

### Shared canonical failure modes

| Mode | Finding |
| --- | --- |
| “Almost all” upgraded to “all” | Absent. Neither type allows exceptions in its range. |
| Induction presupposing termination | Inapplicable. No termination claim is needed. The factorial recursion decreases the input. |
| Probabilistic or averaging heuristics | Inapplicable. No probabilistic step occurs. |
| Circular use of an equivalent claim | Absent. Both translations were derived independently of either corollary's truth. |
| Exceptional sets dropped from density arguments | Inapplicable. There is no density statement. |
| Finite verification overreach | Absent. Boundary tests illustrate the algebra. The witness proves only existence. |
| Convergence of a relaxed or averaged system | Inapplicable. The comparison uses the actual solutions and no convergence argument. |

### Shared named patterns

| Pattern | Finding |
| --- | --- |
| Model-class transport instead of entailment | No axiom or certificate extension is classified. The inverse maps and zero case prove the needed implications. |
| Uniformity from finitely many instances | Absent. No small case supplies the finiteness conclusion or a uniform threshold. |
| Extremal claims in their own units | No extremum is claimed. The coordinate difference is $10-7=3$ in both descriptions. |
| Consequence sentences | Checked. Covers gives the right range, lack of explicit bound and small gap result. |
| Hypotheses used by a quantified argument | Checked. Positivity for cancellation and the full gap restrictions were supplied. No inventory assumption is needed. |
| Inherited premises of a composition | Checked. The only extra fact needed for “the only solution” after the implication is the exact witness. The external assumptions are below. |
| Reproducibility notes | Inapplicable. No command or check count is asserted by the subject for this task. |
| Verifier quotations | Inapplicable. No ruling is quoted in the frozen claim. Standing was excluded. |
| Verdict words spelled in full | Observed. The one verdict appears in full below. |
| Certified brackets | Inapplicable. No numerical routine or periodic data occurs. |
| Harness leg with no failing input | Inapplicable. There is no harness. The hand tests expose both a weakened strict inequality and a truncated subtraction. |
| Gate reading caches | Inapplicable. No gate is used for this verdict. Mechanical correspondence is an explicit assumption. |

## Premises

I found no consumed native corpus claim in the frozen text, including its consequences. No ledger row or pending standing applies. There is no omitted dependency to report. This is one review, with no batch acceptance order or earlier cycle.

I take two facts as given.

1. The supplied `Challenge.lean` is `palomar/Challenge.lean` of the external repository at the commit named above.
2. The theorems proved by that tree's `Solution.lean` have the types written in `Challenge.lean`. Every definition reached by those statements is the same in both.

I checked the two target statements in the supplied module, including the surrounding namespace, imports, definitions and comments. The proof slots there contain `sorry`. I did not use those slots as evidence. No other theorem of the file or result of the preprint serves as a premise.

### Package sources

Paths here are relative to the packages folder. I read the indicated definitions, syntax, instance bodies and relevant elaborator branches directly. For lemmas I checked the indicated statements against the use here. I did not audit their proofs. Anonymous instances are identified by their source signatures and lines.

| File | Declarations and use |
| --- | --- |
| `mathlib/Mathlib/Data/Nat/Notation.lean` | The notation `ℕ` expands to `Nat`. |
| `mathlib/Mathlib/Data/Nat/Factorial/Basic.lean` | I read the recursion of `Nat.factorial` and checked `Nat.factorial_zero`, `Nat.factorial_one`, `Nat.factorial_two`, `Nat.factorial_succ`, `Nat.factorial_pos` and `Nat.factorial_eq_one`. The direct argument avoids using `Nat.factorial_lt` at zero, where its positive input hypothesis fails. |
| `batteries/Batteries/Util/ExtendedBinder.lean` | `Batteries.ExtendedBinder.extBinder` admits the typed binder for $p$. |
| `mathlib/Mathlib/Data/Set/Defs.lean` | `Mathlib.Meta.setBuilder` and the typed branch of `Mathlib.Meta.elabSetBuilder` use `Set.ofPred`. I read `Set`, `Set.ofPred`, `Set.Mem` and the instance `Membership α (Set α)` at line 79. Membership applies the predicate. |
| `mathlib/Mathlib/Data/Fintype/Defs.lean` | `Mathlib.Meta.elabFinsetBuilderSetOf` requires a known expected finite set type `Finset` for this typed form. |
| `mathlib/Mathlib/Data/Finset/Filter.lean` | `Mathlib.Meta.knownToBeFinsetNotSet` returns false with no expected type. `Mathlib.Meta.elabFinsetBuilderSep` needs a membership binder. |
| `mathlib/Mathlib/Order/Interval/Finset/Defs.lean` | `Mathlib.Meta.elabFinsetBuilderIxx` requires a comparison in the binder. Here the comparisons are in the body. |
| `mathlib/Mathlib/Data/Set/CoeSort.lean` | `Set.Elem` and the `CoeSort (Set α) (Type u)` instance at line 40 turn a set into its membership subtype. |
| `mathlib/Mathlib/Basic/Finite/Defs.lean` | `Set.Finite`, `Finite` and `Finite.intro` give the definition used above. I checked `Set.finite_coe_iff`, `finite_iff_exists_equiv_fin` and `Equiv.finite_iff` for the subtype, index set and transfer. |
| `mathlib/Mathlib/Logic/Equiv/Defs.lean` | The notation `≃` and `Equiv` give maps `toFun`, `invFun` and laws `left_inv`, `right_inv`. |

I also read the forwarding import in `mathlib/Mathlib/Data/Finite/Defs.lean` and the statement of `Set.finite_def` in `mathlib/Mathlib/Data/Set/Finite/Basic.lean`. The latter gives a compatible formulation via `Nonempty (Fintype s)`. I used the definition via `Fin` directly.

### Lean core sources

Paths here are relative to the Lean source root. I read the named declarations at the same depth as above. For elaboration I inspected only the relevant syntax and code paths. Private helpers are named as in their source namespace.

| File | Declarations and use |
| --- | --- |
| `Init/Prelude.lean` | `Nat`, `Nat.zero`, `Nat.succ`, `OfNat.ofNat` and `instOfNatNat` fix the domain and numerals. `LE.le`, `instLENat`, `Nat.le` with `refl` and `step`, `LT.lt`, `instLTNat` and `Nat.lt` give weak order and successor order. |
| `Init/Prelude.lean` | `HAdd.hAdd`, `instHAdd`, `Add.add`, `instAddNat`, `Nat.add` and `HMul.hMul`, `instHMul`, `Mul.mul`, `instMulNat`, `Nat.mul` give ordinary recursive arithmetic. For the comment only, `HSub.hSub`, `instHSub`, `Sub.sub`, `instSubNat`, `Nat.sub` and `Nat.pred` give subtraction stopped at zero. |
| `Init/Prelude.lean` | `Eq`, `And`, `Prod` with `Prod.mk`, `Prod.fst`, `Prod.snd`, `Membership.mem`, `Subtype` with `val` and `property`, `Nonempty`, and `Fin` with `val` and `isLt` give the logical and indexing types. |
| `Init/Notation.lean` | I checked the right associative infixes for `Prod` and `And`, the infixes and macro rules for `+`, `*`, `-`, `≤`, `<`, `=`, the `∈` notation and the `{x // p}` expansion to `Subtype`. Arithmetic binds before relations, which bind before conjunction. |
| `Init/Coe.lean` | `CoeSort.coe` is the coercion used in a type position. |
| `Init/Core.lean` and `Init/Data/Fin/Lemmas.lean` | I checked `proof_irrel` and `Subtype.ext` in the first file and `Fin.ext` in the second. Different proofs do not multiply the elements counted. |
| `Init/Data/Function.lean` | `Function.LeftInverse` and `Function.RightInverse` mean the two composites are identities. |
| `Init/Data/Nat/Basic.lean` | I checked `Nat.mul_comm`, `Nat.mul_assoc` and `Nat.one_mul` for reversing factors, grouping them and removing a unit. |
| `Lean/Parser/Term/Basic.lean` and `Lean/Parser/Term.lean` | `Lean.Parser.Term.explicitBinder` and `implicitBinder` in the first file distinguish parentheses and braces. `Lean.Parser.Term.proj` in the second covers numbered and named fields. |
| `Lean/Elab/Binders.lean` | In `Lean.Elab.Term`, `toBinderViews`, `elabBinderViews`, `elabBindersAux` and `elabBindersEx` preserve the three implicit variables and four explicit hypotheses. |
| `Lean/Elab/MutualDef.lean`, `Lean/Meta/ForEachExpr.lean` and `Lean/Meta/Basic.lean` | In order, `Lean.Elab.Term.elabHeaders`, `Lean.Meta.mkForallFVars'` and `Lean.Meta.mkForallFVars` close the type universally. The ordinary hypothesis binders remain even when their proof names do not occur in the conclusion. |
| `Lean/Elab/App.lean` | In `Lean.Elab.Term`, I checked `elabProj`, `elabAppFn`, `elabAppFnId`, `elabAppFnResolutions`, `elabAppLVals`, `elabAppLValsAux`, `resolveLVal`, `resolveLValLoop`, `resolveLValAux`, `findMethod?`, `addLValArg` and the interface of `elabAppArgs`. Numeric projections are one-based. Named fields resolve on the receiver type to `Nat.factorial` and `Set.Finite`. The builder before `.Finite` is elaborated without an expected type. This rules out the `Finset` alternative above. |
| `Lean/Elab/Extra.lean` | In `Lean.Elab.Term.Op`, I checked `elabBinRel`, `elabBinRelCore`, `elabBinOp`, `elabOp`, `toTree`, `analyze`, `applyCoe`, `toExpr`, `toExprCore` and `mkBinOp`. Each relation has natural operands or numerals fixed by natural operands. No other numeric type calls for a cast. |

The projection search also returned field handling in `Lean/Elab/StructInst.lean`. Its `normalizeField` concerns structure construction. I used no result from it.

## Verdict and grading

**refutation-failed** for statement fidelity and partial scope. The added case $a=0$ has no solutions. The small gap theorem states necessity. Direct arithmetic proves the existence expressed in the library and Covers wording.

This verdict is limited to the two frozen statements under the two stated assumptions. I checked source text only. I did not check the archive, the build, kernel acceptance, any proof, the paper's attribution or priority, the other targets or public acceptance. No unresolved notation or instance question remains for this comparison. No numerical tier is sought.
