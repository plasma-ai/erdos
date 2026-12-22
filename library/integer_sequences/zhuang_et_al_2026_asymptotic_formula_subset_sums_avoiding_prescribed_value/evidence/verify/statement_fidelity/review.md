---
name: integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/review
title: "Statement-fidelity review of the Problem 361 asymptotic formula"
desc: |
  The statement review of 2026-12-22 of Zhuang, Li, Cai and Yang's Lean theorem
  on the leading term in Problem 361. Its verdict is refutation-failed. It finds
  one sentence of the claim page's Covers imprecise at c >= 1.
created: 2026-12-22T04:47:48Z
updated: 2026-12-22T04:47:48Z
---

# Statement-fidelity review of the Problem 361 asymptotic formula

***

## Subject and independence

**Reviewer.** An independent reviewer in a fresh context, commissioned for this
review alone and given only its assignment. The reviewer took no part in writing
the claim, the problem page, the result page or the Lean development, and had
not seen the context in which they were written. The reviewer is an AI model
(Fable 5.2) that worked in isolation: it used no network, sent and received no
message, and started no other agent. A grader distinct from the reviewer and
from the authors grades this report. Nothing in this report is a grade.

**Frozen subject.** The subject was frozen at 2026-12-22T03:38:29Z. It is the
text of these two paths:

- `library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/assets/statement_fidelity/mathematical_subject.md`
- `library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/assets/statement_fidelity/Challenge.lean`

The assignment is `assignment.md` in the same folder. Below, a path that starts
with `evidence/` is relative to the card folder
`library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/`.

**External source.** The Lean development is the public repository
`dyzz/erdos-361` at commit `a27274845ab5c3d995cc07c37b3219f3b29c5247`, on Lean
`v4.36.0` and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (tag
`v4.36.0`). This is the external version the review relies on. The reviewer
read an extracted source copy of that tree. The tree was not built, and no Lean
was run.

**Examination date.** 2026-12-22 (UTC).

**Claim scope and convention.** The claim is the text that
`mathematical_subject.md` reproduces: the result page's Statement section, the
claim page's Claim paragraph and the first paragraph of its Covers, read against
the problem's Statement and Formulation in the same file. The assignment maps
the claim to two targets of `Challenge.lean`:

- `Erdos361.Final.erdos361_unconditional` carries every sentence of the result
  page's Statement section, the Claim paragraph, and every sentence of the
  Covers paragraph.
- `Erdos361.Final.exists_nondivisor` carries the existence of the least positive
  integer not dividing $n$, used in `snd`.

The question is whether the Lean target statements say what the claim's
sentences say, and whether the main target answers the problem's Statement in
full or in part. The proofs are not under review. Neither are the words "prove
in Lean", who proved the result first, or how the theorem relates to a preprint.
The assignment adds no convention. The conventions of the Lean files are
compared with the claim's words in the Restatement.

**Independent reasoning and code.** The reasoning is in this report. Two
programs support it, both in `evidence/verify/statement_fidelity/util/`:

- `evaluate_definitions.py` mirrors the Lean definitions in exact arithmetic,
  with the conventions of Lean and Mathlib written out, and compares them with
  the claim's formulas computed by a different route. It reads no input.
- `compare_statement_text.py` compares the declarations of `Challenge.lean` with
  the development's statement files, token by token. It needs an extracted copy
  of the external tree, which the corpus does not hold.

The part "Support files" at the end gives the exact commands and what they
printed.

### Independence record

**Allowed material.** The assignment; the two files of the frozen subject; in
the extracted tree, `Challenge.lean`, `CoreJia/Erdos361/Main.lean`,
`E361/Erdos361/Model/Final/Statement.lean` and `E361/Erdos361/W0/Contract.lean`;
the source of Mathlib and of Lean's core library at the pinned revisions; and
the rule pages `docs/verification.md` (in full), `docs/anatomy.md` (sections
"Tiers" and "Problems and claims") and `docs/lean_authoring.md` (sections
"Statement fidelity and data discipline" and "Statement fidelity and
validation") at the corpus commit of 2026-12-22T03:38:29Z.

**Actually read.**

- The assignment, in full.
- `mathematical_subject.md` and the corpus copy of `Challenge.lean`, in full.
- In the tree: `CoreJia/Erdos361/Main.lean`,
  `E361/Erdos361/Model/Final/Statement.lean` and
  `E361/Erdos361/W0/Contract.lean`, in full. The tree's `Challenge.lean` was
  compared byte for byte with the corpus copy and found identical. Module
  comments and short proofs are visible in these files. The comments mention a
  paper, a progress file and upstream definitions; none was followed. The proofs
  were not audited, and nothing here relies on them or on the comments.
- Mathlib and Lean core: the files and declarations listed under Premises, each
  at the reading depth given there.
- `docs/verification.md`: the opening, "When to verify", "Independence and the
  assignment", "Exact subjects and durable evidence", "Independent routes and
  repeated review", "Grading and claim standing" and the whole of
  "Erdos-specific". The sections "Report contract" and "Audit checklist" were
  read in the assignment's copy. A scratch comparison found each of the 25
  copied paragraphs of the assignment's section 4 verbatim on the rule pages.
- `docs/anatomy.md`, sections "Tiers" and "Problems and claims".
- `docs/lean_authoring.md`, the two sections named above.

**Not read.** No other page of the corpus, no ledger, no history, no other file
of the external tree, and nothing about the problem or the result from outside.
No web search was made. The links in `mathematical_subject.md` were not
followed.

**Frozen subject unchanged.** What was read is the frozen text of the two paths
above. The reviewer changed neither file.

**Exposure.** No excluded material about the subject reached the reviewer. Three
things are disclosed.

- The tool the reviewer ran in placed three general instruction files in its
  context. The first is a user-level instruction file: it holds rules for heavy
  local jobs and for version-control accounts and commit identity. The second is
  an organization-level instruction file for coding agents: it holds general
  rules on workflow, consistency, scope, communication and testing. The third is
  the corpus repository's root instruction file for coding agents: it describes
  the repository, its build and check commands, its binding conventions and its
  repository-specific rules. None of the three says anything about Problem 361,
  this claim, its source or the Lean development. The third states general rules
  that this report follows, such as naming a subject by path and date.
- The operating instructions that came with the assignment gave file locations,
  working rules and this report's first line. They held no mathematics and no
  view on the subject.
- To see whether the report folder existed, the reviewer listed the file names
  in the frozen-subject folder and in the card's `evidence/` folder. The second
  listing showed the name of an index page, which was not opened.

**Assignment defects and limits.** No omitted ledger row was found: the Claim
and Covers paragraphs name no corpus claim, as the assignment says. Two points
are disclosed. Neither blocks the review.

- The table row for `exists_nondivisor` calls it "the existence of the least
  positive integer not dividing $n$". The theorem states the existence of some
  positive integer not dividing $n$. The least one is then taken by `Nat.find`.
  The finding on that row says so. This is a wording point in the assignment,
  not in the claim.
- The read set does not include the module `Erdos361.W0.Foundations`, which
  `Statement.lean` imports and whose namespace it opens, nor the modules between
  `CoreJia/Erdos361/Main.lean` and `Statement.lean`. So this review shows that
  the development's statement files have the same text as `Challenge.lean`. It
  cannot show from reading alone that the same text elaborates to the same terms
  there, or that the name `Erdos361.Final.Erdos361Asymptotic` in `Main.lean` is
  the declaration of `Statement.lean`. That is the business of the mechanical
  record, which compares the two statement closures. The verdict below is about
  `Challenge.lean`, which imports Mathlib alone.

## Restatement

### The targets, unfolded

Every declaration below is in `Challenge.lean`. Names in the first group are in
the namespace `Erdos361.W0Contract`, the others in `Erdos361.Final`. Each is
unfolded to names of Mathlib or of Lean's core library.

- `intervalMass A d`, for a set $A$ of reals and a real $d$, is
  `(volume (A ∩ Set.Icc 0 d)).toReal`: the Lebesgue measure of $A\cap[0,d]$,
  sent to a real number by `ENNReal.toReal`.
- `gamma k`, for a natural number $k$, is the union over all natural $j$ of the
  open intervals `Set.Ioo` from $(j+1)/(k+2)$ to $(j+1)/(k+1)$, with real
  arithmetic.
- `envelope d` is `sSup` of the `Set.range` of
  $k\mapsto$ `intervalMass (gamma k) d` over natural $k$.
- `AvoidsSubsetSum n A`, for a natural $n$ and a finite set $A$ of naturals,
  says: for every $B$ in `A.powerset`, $n\ne\sum_{a\in B}a$.
- `maxSubsetSumAvoidingCard N n` is the `Finset.sup` of `Finset.card` over the
  members of `(Finset.Icc 1 N).powerset` that satisfy `AvoidsSubsetSum n`
  (`Finset.filter`; the file declares the `Decidable` instance it needs).
- `subsetSumAvoidanceNumber c n`, for a real $c$, is
  `maxSubsetSumAvoidingCard ⌊c * n⌋₊ n`, where `⌊ ⌋₊` is `Nat.floor` of the real
  product of $c$ and the cast of $n$.
- `fNorm c n` is the cast of `subsetSumAvoidanceNumber c n` divided, in the
  reals, by the cast of $n$.
- `exists_nondivisor`: for every natural $n$ with $0<n$ there is a natural $q$
  with $0<q$ and $q\nmid n$.
- `snd n` is `Nat.find (exists_nondivisor hn)` when $0<n$, and $0$ otherwise.
- `stair p d`, for a natural $p$ and a real $d$, is the sum over $j$ in
  `Finset.range (p - 1)` of $\max(0,\ d-j/(p-1))$, divided by $p$. The
  subtraction $p-1$ is taken in the naturals and then cast; the divisions are
  real.
- `primeValues n d` is the set $\{0\}$ together with all reals $x$ such that
  some natural $p$ has `p.Prime`, $p\nmid n$ and $x=$ `stair p d`.
- `primeEnvelope n d` is `sSup (primeValues n d)`.
- `mPrime n d` is the `max` of $d/$`snd n` (real division by the cast) and the
  `max` of `primeEnvelope n d` and `envelope d`.
- `finalMainTerm c n` is `mPrime n c` if $c\le1/2$; otherwise
  $c-1/2+$ `mPrime n (1 - c)` if $c<1$; otherwise $c-1/2$. The numeral $1/2$ is
  real.
- `finalMainTerm._proof_1` is a theorem of type `Nat.AtLeastTwo (1 + 1)`, made a
  local instance before `finalMainTerm`. It is discussed under "Strongest
  attack".
- `ErrorTendsToZero f g`, for two real sequences indexed by the naturals, is
  `Filter.Tendsto (fun n => f n - g n) Filter.atTop (nhds 0)`.
- `Erdos361Asymptotic` is: for every real $c$, if $0<c$ then
  `ErrorTendsToZero (fNorm c) (finalMainTerm c)`.
- `erdos361_unconditional` has type `Erdos361Asymptotic`. `Challenge.lean`
  closes it with `sorry`, as a statement file does. The development proves it in
  `CoreJia/Erdos361/Main.lean`.

### The targets in ordinary words

**Main target.** For a natural number $n$ and a natural number $N$, let $F(N,n)$
be the largest number of elements of a set $A\subseteq\{1,\ldots,N\}$ such that
no subset $B$ of $A$ has $\sum_{a\in B}a=n$. Here $B$ ranges over all subsets:
the empty one, the one-element ones and $A$ itself. Each element of $A$ is used
at most once. If no such $A$ exists, $F(N,n)=0$. That happens only for $n=0$.

For a natural $n\ge1$ let $q(n)$ be the least natural $q\ge1$ that does not
divide $n$. For a natural $p\ge1$ and a real $d$ let

$$
P_p(d)=\frac1p\sum_{j=0}^{p-2}\max\Bigl(0,\ d-\frac j{p-1}\Bigr).
$$

For real $d\ge0$ and $n\ge1$ let $E_n(d)$ be the supremum of the set that holds
$0$ and every $P_p(d)$ with $p$ prime and $p\nmid n$. For a natural $K\ge1$ let
$G_K=\bigcup_{J\ge1}\bigl(\frac J{K+1},\frac JK\bigr)$, and let $S(d)$ be the
supremum over $K\ge1$ of the Lebesgue measure of $G_K\cap[0,d]$. Put

$$
M_n(d)=\max\Bigl\{\frac d{q(n)},\ E_n(d),\ S(d)\Bigr\}.
$$

Let $\Gamma_n(c)$ be $M_n(c)$ if $c\le\frac12$, be $c-\frac12+M_n(1-c)$ if
$\frac12<c<1$, and be $c-\frac12$ if $c\ge1$.

The main target says: for every real $c>0$, for every $\varepsilon>0$ there is
$N_0$ such that for all natural $n\ge N_0$,

$$
\Bigl|\frac{F(\lfloor cn\rfloor,n)}n-\Gamma_n(c)\Bigr|<\varepsilon .
$$

The quantifier on $c$ is outermost. $N_0$ may depend on $c$ and on
$\varepsilon$. The target has one hypothesis, $0<c$. Its values at $n=0$ are
defaults of Lean's total operations and do not enter a limit at infinity.

**Second target.** For every natural $n\ge1$ there is a natural $q\ge1$ that
does not divide $n$.

### Comparison with the claim

- **The extremal function.** The claim's $f_c(n)$ is "the largest size of a set
  $A\subseteq\{1,\ldots,\lfloor cn\rfloor\}$ such that $n$ is not the sum of a
  subset of $A$", for $n\ge1$. This is $F(\lfloor cn\rfloor,n)$. For $c>0$ and
  $n\ge0$ the product $cn$ is nonnegative, so `Nat.floor` is the ordinary floor.
  `Finset.Icc 1 N` is $\{1,\ldots,N\}$. For $n\ge1$ the empty set avoids $n$, so
  the `Finset.sup` is a maximum over a nonempty finite family. It is also the
  maximum of the problem's Statement: the same ground set, the same condition.
- **The least nondivisor.** The claim's $q(n)$ is `snd n` for $n\ge1$:
  `Nat.find` returns the least natural that satisfies $0<q\wedge q\nmid n$.
- **The prime score.** The claim's $P_p(d)$ is `stair p d` for every prime $p$:
  `Finset.range (p - 1)` is $\{0,\ldots,p-2\}$, and the cast of the natural
  $p-1$ is the real $p-1$ because $p\ge1$. The claim takes the supremum over the
  primes $p\nmid n$. Lean takes the supremum of that set with $0$ added. The two
  agree for $n\ge1$ and $d\ge0$: the set of such primes is not empty, and every
  $P_p(d)\ge0$. The set is bounded above by $d$, so `sSup` is its least upper
  bound. No composite $p$ enters: `primeValues` asks for `p.Prime`.
- **The interval score.** The claim's $S(d)$ takes the supremum over integers
  $k\ge1$ of the length of $[0,d]\cap\bigcup_{j\ge1}(\frac j{k+1},\frac jk)$.
  Lean indexes from zero: its $k$ and $j$ stand for the claim's $k+1$ and $j+1$.
  The map is a bijection from pairs of naturals onto pairs of positive integers,
  so the two families of sets are the same family. The measure of a subset of
  $[0,d]$ is at most $d$, so `toReal` returns the measure and `sSup` is the
  least upper bound.
- **The maximum of three.** The claim's $M_n(d)$ for $0<d\le\frac12$ is
  `mPrime n d`.
- **The three ranges.** The claim's ranges $0<c\le\frac12$, $\frac12<c<1$ and
  $c\ge1$ are the three branches of `finalMainTerm` under $0<c$. The endpoint
  $c=\frac12$ is in the first range in both, and $c=1$ in the third in both. In
  the second range $1-c$ lies in $(0,\frac12)$, so the claim page's
  $\Gamma_n(1-c)$ equals the result page's $M_n(1-c)$.
- **The limit and the quantifiers.** The claim says that
  $f_c(n)/n-\Gamma_n(c)\to0$ as $n\to\infty$ for each fixed real $c>0$, with the
  limit taken for each $c$ separately. The target is
  $\forall c>0$, `Tendsto` of the difference along `atTop` to `nhds 0`, which is
  the same statement. No rate, no uniformity in $c$ and no exact value appear in
  either.

Lean's total operations return a default in these places. None is reached for
$n\ge1$ and $c>0$.

- Division by zero is zero: in `fNorm` at $n=0$, in `mPrime` at $n=0$ (where
  `snd 0 = 0`), and in `stair` at $p=0$ and $p=1$, which are not prime.
- Natural subtraction is truncated: $p-1$ at $p=0$.
- `sSup` of an empty or unbounded set of reals is $0$: both sets are nonempty
  and bounded above by $d$ when $d\ge0$.
- `ENNReal.toReal` of $\infty$ is $0$: the measures are at most $d$.
- `Nat.floor` of a negative real is $0$: $cn\ge0$.
- `Finset.sup` of an empty family is $0$: the family is empty only at $n=0$,
  where the empty subset already sums to $n$.

### The development's statement files against `Challenge.lean`

`compare_statement_text.py` finds that the eighteen declarations that
`Challenge.lean` shares with the development have the same tokens in both, once
comments are removed:

- `intervalMass`, `gamma` and `envelope` in `E361/Erdos361/W0/Contract.lean`;
- `AvoidsSubsetSum`, its `Decidable` instance, `maxSubsetSumAvoidingCard`,
  `subsetSumAvoidanceNumber`, `fNorm`, `exists_nondivisor` with its proof,
  `snd`, `stair`, `primeValues`, `primeEnvelope`, `mPrime`, `finalMainTerm`,
  `ErrorTendsToZero` and `Erdos361Asymptotic` in
  `E361/Erdos361/Model/Final/Statement.lean`;
- the statement of `Erdos361.Final.erdos361_unconditional` in
  `CoreJia/Erdos361/Main.lean`, whose type is
  `Erdos361.Final.Erdos361Asymptotic`.

The differences are these.

- `Challenge.lean` alone holds `finalMainTerm._proof_1` and the line that makes
  it a local instance.
- `Statement.lean` also imports `Erdos361.W0.Foundations` and opens
  `Erdos361.W0Foundations`. `Challenge.lean` imports six Mathlib modules: the
  four of `Contract.lean` and the two of `Statement.lean`. It opens
  `MeasureTheory` for the whole file, where the development opens it in
  `Contract.lean` only.
- The development files hold further declarations that the targets do not use:
  `prefixMass`, `Admissible` and `W0` in `Contract.lean`, and in
  `Statement.lean` the variant with repeated summands (`AvoidsRepeatedSum`,
  `repeatedAvoidanceCard`, `gNorm`) and ten lemmas.
- The proof of the main target is `sorry` in `Challenge.lean` and the term
  `Erdos361.Paper.erdos361_paper` in `Main.lean`.

So each name is defined in the development's statement files by the same text as
in `Challenge.lean`. The limit of this finding is stated under "Assignment
defects and limits" above.

## Checklist

### Erdos-specific audit checklist

- **Quantifiers and scope.** No defect in the targets. The target quantifies
  every real $c>0$ outside a genuine limit in $n$: not almost all $c$, not a
  limit inferior or superior, and not a statement for all $n$. The boundary
  cases $c=\frac12$ and $c=1$ fall in the same ranges as in the claim. The
  claim's $n\ge1$ against Lean's $n\ge0$ makes no difference to a limit. One
  scope sentence of the Covers is imprecise at $c\ge1$; see the finding on
  sentence C5.
- **Circularity.** Not found at the level of statements. The main target takes
  no hypothesis but $0<c$, and its type is a definition of the statement file,
  not an assumption. `exists_nondivisor` is used by `snd` only as the existence
  proof that `Nat.find` needs. The proof is outside this review.
- **Model and convention changes.** No defect. Every convention that could
  change the object was checked: totalized division, truncated subtraction, the
  default of `sSup`, `toReal`, `Nat.floor`, the bottom of `Finset.sup`, the
  indices from zero, the added $0$ in `primeValues`, and the types of the
  numerals. None changes the object for $n\ge1$ and $c>0$. The target is about
  sums of distinct elements, the actual object of the problem. The development
  also defines a variant with repeated summands, which the target does not use.
- **Finite and statistical overreach.** Not present in the subject, which states
  a limit and cites no finite case. The reviewer's finite computations test
  conventions and units. They are not offered as evidence for the limit.
- **Uniformity.** No defect. The claim disclaims a rate and uniformity in $c$,
  and the target asserts neither. The Covers word "leading term" needs
  $\Gamma_n(c)$ to stay away from zero for fixed $c$. It does:
  $\Gamma_n(c)\ge S(c)>0$ for $0<c\le\frac12$, and $\Gamma_n(c)\ge c-\frac12>0$
  for $c>\frac12$. This bound depends on $c$ and is claimed for fixed $c$ only.
- **Extremal conclusions.** No defect. The statement has four extremal objects.
  The maximum $f_c(n)$ is over a finite family that is nonempty for $n\ge1$. The
  least nondivisor exists for $n\ge1$. The two suprema are over nonempty sets
  bounded above by $d$, so `sSup` gives the supremum. They were computed in the
  claim's own units, as exact rationals: $S(\frac12)=\frac16$, attained at
  $k=2$; $P_3(\frac12)=\frac16$; $\Gamma_n(\frac12)\in\{\frac14,\frac16\}$.
- **Consequences and composition.** One wording finding. The consequence
  sentences were attacked one by one: "no rate, no uniformity, no exact value";
  "leading term"; "the error is $o(n)$"; "converges exactly when
  $\Gamma_n(c)$ does"; "does not itself say for which $c$"; and the reflection
  $\Gamma_n(c)=c-\frac12+\Gamma_n(1-c)$. All hold of the target except that the
  fifth is imprecise at $c\ge1$. The target consumes no clause of another claim.
- **Computation.** The subject holds no computation. The reviewer's programs use
  exact rationals and integers, exit nonzero on a failed check, and raise when a
  cutoff is not certified.
- **Reproduction.** The subject states no rerun command and no coverage line.
  The mechanical record is not part of this subject. The reviewer's commands are
  given under "Support files" and were run from the retained files.
- **Source and verdict fidelity.** No defect for the Lean source: comparing the
  claim's description of the theorem with `Challenge.lean` at the named commit
  is the whole of this review. What the Formulation says about Erdős and Graham,
  about erdosproblems.com and about a note was not checked. Those sources are
  outside the read set, and that text is not the claim.

### Shared canonical failure modes

- **"Almost all" upgraded to "all".** Not present. Claim and target both say
  every real $c>0$, and neither is a density statement.
- **Induction that presupposes termination.** Does not apply. The statements are
  not inductive, and no proof is reviewed.
- **Heuristics presented as proofs.** Does not apply. No heuristic appears in
  the statements.
- **Circular use of an equivalent statement.** Not found at the level of
  statements; see "Circularity" above.
- **Exceptional sets dropped.** Does not apply. The claim has no exceptional
  set. The value $n=0$ is outside the claim's range $n\ge1$.
- **Finite verification cited as more.** Not present in the subject. The
  reviewer's finite checks are not cited for the limit.
- **A relaxed or averaged system standing in for the actual objects.** Not
  present. The limit is that of the actual normalized maximum minus the main
  term. It is not an average over $n$, and it is not the variant with repeated
  summands.

### Named patterns

- **Model-class transport instead of entailment.** Does not apply. No axiom
  system or certificate class is classified.
- **Uniformity from finitely many instances.** Not present. No constant is
  claimed uniform in $c$ or in $n$.
- **Extremal claims in the claim's own units.** Done; see "Extremal conclusions"
  above and the first weakest step.
- **Consequence sentences are claim surfaces.** Done; each was attacked on its
  own. Sentence C5 is the one finding.
- **Carry hypotheses actually used.** No defect. The hypothesis $0<c$ is in both
  claim and target. The hypothesis $0<n$ of `exists_nondivisor` is needed: every
  natural divides $0$. Boundedness of the two supremum sets is not assumed. It
  holds, and it was checked.
- **A composition inherits its unproved premises.** The claim consumes no corpus
  claim. This verdict inherits two premises that it does not certify: that the
  supplied files are the external repository's at the named commit, and that the
  development proves the type `Challenge.lean` writes, which is the mechanical
  record's finding.
- **Reproducibility notes are claims.** The subject has none. The reviewer's
  rerun lines were run as written.
- **Verifier quotations are claims.** Not for the reviewer: the subject excludes
  standing text, and the rule gives this check to the grader or integrator.
- **Verdict words spelled in full.** Done.
- **Certified-bracket functions fail loudly.** The reviewer's routine for
  $M_n(d)$ evaluates finitely many primes and indices and bounds the rest. It
  raises when the bound does not certify the cutoff. One instance was derived by
  hand first, $\Gamma_n(\frac12)$ under "Strongest attack", and the code agrees
  with it.
- **A harness leg with no failing input is decoration.** Each leg has a named
  failing input: a denominator $j/p$, a sum from $j=1$, a division by $p-1$, an
  unshifted index $k$, the wrong constants $\frac14$ and $\frac13$, and one
  changed token of `stair`. The programs confirm that each is detected.
- **A gate that reads caches.** Does not apply to the subject. The reviewer's
  programs recompute everything on each run and read no earlier output.

The two neighboring disciplines: no statistical inference is made, so correlated
samples do not arise; and the coverage of each check is stated where the check
is used.

## Weakest steps

**1. The interval score: index shift, measure and supremum.** Put $K=k+1$ and
$J=j+1$. Then $(j+1)/(k+2)=J/(K+1)$ and $(j+1)/(k+1)=J/K$, and the map
$(k,j)\mapsto(K,J)$ sends pairs of naturals one to one onto pairs of positive
integers. So `gamma k` is the claim's set
$\bigcup_{J\ge1}(\frac J{K+1},\frac JK)$, and the range over natural $k$ is the
claim's family over $K\ge1$. The set `gamma k` is open. Its part in $[0,d]$ has
measure at most that of $[0,d]$, which is $d$ for $d\ge0$ (`Real.volume_Icc`,
`MeasureTheory.measure_mono`). So the measure is finite and `toReal` returns it.
The range is nonempty and bounded above by $d$, so `Real.isLUB_sSup` makes
`envelope d` the least upper bound. The claim's "length" is this measure: for
$d\le\frac12$ the pieces that meet $[0,d]$ have $J\le K$, are pairwise disjoint,
and have total length $\sum_J(\min(d,\frac JK)-\frac J{K+1})$ over the $J$ with
$\frac J{K+1}<d$. In the claim's units, at $d=\frac12$: the pieces that meet
$[0,\frac12]$ are those with $J\le L$, where $L=\lfloor K/2\rfloor$, and each of
them lies in $[0,\frac12]$ whole. So the length is $L(L+1)/(2K(K+1))$. That is
$0$ at $K=1$, $\frac16$ at $K=2$, $\frac1{12}$ at $K=3$, and at most
$(K+2)/(8(K+1))\le\frac3{20}$ for $K\ge4$. So $S(\frac12)=\frac16$. The program
confirms the index shift on 5400 cases and detects the unshifted index.

**2. The prime score and the least nondivisor.** For a prime $p$ put
$m=p-1\ge1$. `Finset.range (p - 1)` is $\{0,\ldots,m-1\}=\{0,\ldots,p-2\}$
(`Finset.mem_range`), the cast of the natural $p-1$ is the real $m\ne0$, and the
outer division is by $p\ne0$. So `stair p d` is the claim's $P_p(d)$.
`Nat.Prime` is irreducibility in the naturals, which `Nat.prime_def` shows to be
the usual notion. For $d\ge0$ each of the $m$ terms lies in $[0,d]$, so
$0\le P_p(d)\le dm/p\le d$. For $n\ge1$ every prime above $n$ fails to divide
$n$. So `primeValues n d` is nonempty and bounded, `sSup` is its supremum, and
adding $0$ to a nonempty set of nonnegative numbers does not change the
supremum. In closed form, for $0<d\le1$ and $J=\lceil dm\rceil$,
$P_p(d)=(Jd-J(J-1)/(2m))/(m+1)$. The program checks this against the literal
Lean sum on 4140 cases and detects three mutants. For `snd`: `Nat.find` returns
a natural that satisfies the predicate (`Nat.find_spec`) and is at most every
natural that does (`Nat.find_min'`). The predicate is $0<q\wedge\neg(q\mid n)$;
the notation `¬q ∣ n` parses as the negation of $q\mid n$. So `snd n` is the
least positive integer that does not divide $n$. It is at least $2$, so the
division $d/$`snd n` is an ordinary one.

**3. The extremal function and the limit.** `FloorSemiring.gc_floor` gives, for
a real $a\ge0$, that $m\le\lfloor a\rfloor_+$ exactly when $m\le a$. So
`⌊c * n⌋₊` is the greatest natural at most $cn$. `Finset.mem_Icc`,
`Finset.mem_powerset` and `Finset.mem_filter` make the family exactly the sets
$A\subseteq\{1,\ldots,N\}$ with `AvoidsSubsetSum n A`. `Finset.sup_le_iff` and
`Finset.le_sup` make `Finset.sup` the least upper bound of the cardinalities in
the naturals, with value $0$ on an empty family. For $n\ge1$ the family holds
the empty set, so the value is attained (`Finset.exists_mem_eq_sup`) and is the
claim's maximum. The condition quantifies all subsets $B$. A set that contains
$n$ fails through $B=\{n\}$, as it should under "$n$ is not the sum of a subset
of $A$". The program compares a literal enumeration of this definition with a
separate search on all $N\le8$ and $1\le n\le12$. Then `fNorm c n` is
$f_c(n)/n$ for $n\ge1$. By `Metric.tendsto_atTop`, `Tendsto` along `atTop` to
`nhds 0` is the $\varepsilon$ and $N_0$ statement of the Restatement. A limit at
infinity ignores $n=0$, where both sequences take default values.

These three compose without a gap. The difference sequence of the target equals
$f_c(n)/n-\Gamma_n(c)$ at every $n\ge1$, with $f_c$ and $\Gamma_n$ as the
claim defines them, and the target asserts that it tends to zero for each
$c>0$.

## Strongest attack

**Attack A: the Covers paragraph against the main term.** The Covers says that
the theorem reduces the convergence of $f_c(n)/n$ to that of $\Gamma_n(c)$ and
"does not itself say for which $c$ that happens". If the target said more, the
paragraph would say less than it should. If the reduction failed, it would say
too much. The attack evaluated the main term.

- For $c\ge1$ the main term is $c-\frac12$ and does not depend on $n$: both
  conditions of `finalMainTerm` fail. At such $c$ the target reads
  $f_c(n)/n-(c-\frac12)\to0$, which is $f_c(n)/n\to c-\frac12$. So for $c\ge1$
  the target is itself a statement of convergence, with the limit. The sentence
  "does not itself say for which $c$" passes over this. The attack succeeds to
  this extent: the sentence is imprecise at $c\ge1$. It is not false: the
  theorem does not say for which $c$ in $(0,1)$ convergence holds, so it does
  not determine the set of such $c$.
- For $c=\frac12$ the main term takes two values. $P_2(\frac12)=\frac14$. For an
  odd prime $p$, with $m=p-1$ even, the positive terms are
  $j=0,\ldots,\frac m2-1$ and sum to $(m+2)/8$, so
  $P_p(\frac12)=(p+1)/(8p)\le\frac16$, with equality at $p=3$. The first weakest
  step gives $S(\frac12)=\frac16$. The first score is $1/(2q(n))$, which is
  $\frac14$ for odd $n$ and at most $\frac16$ for even $n$. So
  $\Gamma_n(\frac12)=\frac14$ for odd $n$ and $\frac16$ for even $n$. The
  program confirms this for all $n\le2000$ with certified cutoffs. With the
  target, $f_{1/2}(n)/n$ then has the two limit points $\frac14$ and $\frac16$
  and does not converge.

The second point is the reviewer's own consequence. The target does not state
it, the supplied text does not claim it, and no kernel checked it. It shows that
the reduction sentence has content, and that an answer to the problem's second
question at $c=\frac12$ is a short computation away from the target. It does not
make the target a full answer: the target states no convergence and no
divergence for $0<c<1$. So the attack on the scope "partial" fails. The attack
on the sentence C5 succeeds as an imprecision, and a replacement is given in the
findings.

**Attack B: default values.** The attack looked for a default of a total
operation that is reached for $n\ge1$ and $c>0$, which would make the Lean main
term differ from the claim's. A supremum over an unbounded set would be $0$; a
measure of $\infty$ would become $0$; a division by zero would be $0$. The list
at the end of the Restatement gives every such place. Each is reached only at
$n=0$ or at $p\in\{0,1\}$. The attack fails.

**Attack C: a different statement in the development.** The text comparison
finds one declaration that `Challenge.lean` adds, `finalMainTerm._proof_1`. Its
type is `Nat.AtLeastTwo (1 + 1)`, and `Nat.AtLeastTwo` is a class in `Prop`
(`Mathlib/Data/Nat/Init.lean`). So the theorem is a proof of a proposition, and
no term's value depends on which proof is used. The only terms of the statement
that ask for such evidence are the numerals $2$ of the real $1/2$, through
`instOfNatAtLeastTwo` (`Mathlib/Data/Nat/Cast/Defs.lean`), whose value is the
cast of the natural $2$ whatever the evidence is. So the added lines cannot
change the value of `finalMainTerm`. They name a proof, and the file's comment
says they follow the development's separate statement module. The other
differences are the imports and opened namespaces listed in the Restatement.
The attack fails for `Challenge.lean`. For the development it stops at the limit
already stated: the same text was found, and the read set does not show the
elaboration.

**Attack D: the numerals and casts.** If $1/2$ in `finalMainTerm` were a
division of naturals it would be $0$, and the first range would be empty for
$c>0$. It is not: the comparison is with the real $c$, and Lean's elaborator for
arithmetic inserts coercions at the leaves towards the largest type
(`Lean/Elab/Extra.lean`, module documentation), so both numerals are real. The
evidence of Attack C agrees: a natural numeral needs no `Nat.AtLeastTwo`. In
every other division of the statement one operand is ascribed to the reals in
the source: the cast numerator of `fNorm`, the $(j:\mathbb R)$ of `stair`, the
real $d$, and the casts in `gamma`. The only natural subtraction, $p-1$, is
ascribed to the naturals on purpose and is exact for $p\ge1$. The attack fails.
No Lean was run, so this reading rests on the source and on the documented
behaviour of the elaborator.

**Attack E: the object.** A statement about sums with repetition, or about
subsets with at least two elements, would be a different problem. The target's
condition quantifies $B$ over `A.powerset` and sums each element of $B$ once.
The development's repeated-sum variant is a separate definition that the target
does not reach. A probe at small $n$ agrees: for $c=1$ the search gives
$|f_1(n)-\frac n2|\le\frac12$ for all $n\le24$, and for $c=\frac32$ it gives
$|f_{3/2}(n)-n|\le1$ for all $n\le20$. The attack fails. The probe says nothing
about the limit.

## Premises

**Consumed corpus claims.** None. The frozen subject names no corpus claim, and
the reviewer found none consumed. The claim ledger was not read. There is no
batch and no acceptance order.

**Explicit assumption.** The supplied Lean files are the files of the external
repository `dyzz/erdos-361` at the commit named above, from which the preparer
of the assignment downloaded them. This is taken as given and is not under
review.

**Premise from the mechanical record.** That the development's proof term has
the type `Challenge.lean` writes, with every definition the statement reaches
identical in both, and that the kernel accepts it, is the finding of a separate
record. This review neither read nor checked that record.

**External-source interface.** The tree files read, each in full: for statements
and definitions, `Challenge.lean`, `E361/Erdos361/Model/Final/Statement.lean`
and `E361/Erdos361/W0/Contract.lean`; for the target's declaration line,
`CoreJia/Erdos361/Main.lean`. Proofs were not verified.

**Mathlib declarations**, by path relative to the Mathlib source root. "Read"
means the definition or the statement was read. No proof was read.

- `Mathlib/Data/Finset/Lattice/Fold.lean`: `Finset.sup` (definition),
  `Finset.sup_empty`, `Finset.sup_le_iff`, `Finset.le_sup`,
  `Finset.exists_mem_eq_sup` (statements).
- `Mathlib/Order/Nat.lean`: `Nat.instOrderBot`, `Nat.bot_eq_zero` (read).
- `Mathlib/Order/Interval/Finset/Defs.lean`: `Finset.mem_Icc` (statement).
  `Mathlib/Order/Interval/Finset/Nat.lean`: `Nat.instLocallyFiniteOrder`
  (located, not expanded).
- `Mathlib/Data/Finset/Powerset.lean`: `Finset.mem_powerset`.
  `Mathlib/Data/Finset/Filter.lean`: `Finset.mem_filter`.
  `Mathlib/Data/Finset/Range.lean`: `Finset.mem_range`.
  `Mathlib/Data/Finset/Card.lean`: `Finset.card` (statements and header).
- `Mathlib/Algebra/BigOperators/Group/Finset/Defs.lean`: `Finset.prod`, of which
  `Finset.sum` is the additive form (header).
- `Mathlib/Algebra/Order/Floor/Defs.lean`: `FloorSemiring` (fields),
  `Nat.floor`, the notation `⌊a⌋₊`, `Nat.le_floor_iff`,
  `FloorRing.toFloorSemiring` (read).
  `Mathlib/Algebra/Order/Floor/Semiring.lean`: `Nat.floor_of_nonpos`,
  `subsingleton_floorSemiring` (statements).
- `Mathlib/Algebra/Order/Archimedean/Real/Basic.lean`: the instances
  `FloorRing ℝ` (located) and `SupSet ℝ` (definition), `Real.sSup_def`,
  `Real.isLUB_sSup`, `Real.sSup_empty`, `Real.sSup_of_not_bddAbove`
  (statements).
- `Mathlib/Data/Nat/Find.lean`: `Nat.findX`, `Nat.find`, `Nat.find_spec`,
  `Nat.find_min`, `Nat.find_min'` (read).
- `Mathlib/Data/Nat/Prime/Defs.lean`: `Nat.Prime` (definition), `Nat.prime_def`,
  `Nat.Prime.two_le` (statements).
- `Mathlib/Data/Nat/Init.lean`: `Nat.AtLeastTwo` and its instance for $n+1$
  (read). `Mathlib/Data/Nat/Cast/Defs.lean`: `instOfNatAtLeastTwo` (read).
- `Mathlib/MeasureTheory/Measure/MeasureSpaceDef.lean`:
  `MeasureTheory.MeasureSpace` and the export of `volume` (read).
- `Mathlib/MeasureTheory/Measure/Haar/OfBasis.lean`:
  `measureSpaceOfInnerProductSpace`, `Real.measureSpace` (read).
- `Mathlib/MeasureTheory/Measure/Lebesgue/Basic.lean`:
  `Real.volume_eq_stieltjes_id`, `Real.volume_val`, `Real.volume_Icc`,
  `Real.volume_Ioo` (statements).
- `Mathlib/MeasureTheory/OuterMeasure/Basic.lean`: `MeasureTheory.measure_mono`
  (statement).
- `Mathlib/Basic/ENNReal/Basic.lean`: `ENNReal.toNNReal`, `ENNReal.toReal`
  (definitions), `ENNReal.toReal_ofReal`, `ENNReal.toReal_top` (statements).
  `Mathlib/Data/ENNReal/Basic.lean` only imports that file.
- `Mathlib/Order/Interval/Set/Defs.lean`: `Set.Ioo`, `Set.Icc` (definitions).
  `Mathlib/Order/SetNotation.lean`: `Set.iUnion`, `Set.mem_iUnion`.
  `Mathlib/Data/Set/Operations.lean`: `Set.range` (read).
- `Mathlib/Order/Filter/Defs.lean`: `Filter.Tendsto`.
  `Mathlib/Order/Filter/AtTopBot/Defs.lean`: `Filter.atTop`.
  `Mathlib/Topology/MetricSpace/Pseudo/Defs.lean`: `Metric.tendsto_atTop`
  (read).
- `Mathlib/Algebra/GroupWithZero/Defs.lean`: `inv_zero`.
  `Mathlib/Algebra/GroupWithZero/Basic.lean`: `div_zero` (statements).
- `Mathlib/Basic/Real/Basic.lean`: the instances `Max ℝ` and `Real.linearOrder`
  (located, not expanded).

Taken at their standard meaning without opening a file: the cast of a natural to
a real, the distance on the reals, the union and the singleton of sets, and
`ite` and `dite`.

**Lean core declarations**, by path relative to the Lean source root `src/lean`.

- `Init/Data/Nat/Div/Basic.lean`: the instance `Dvd Nat` (definition).
- `Init/Data/Nat/Dvd.lean`: `Nat.dvd_zero`, `Nat.zero_dvd`, `Nat.one_dvd`
  (statements).
- `Init/Data/Nat/Lemmas.lean`: `Nat.not_dvd_of_pos_of_lt` (statement).
- `Init/Data/Nat/Basic.lean`: `Nat.instNeZeroSucc`, `Nat.zero_sub`,
  `Nat.sub_eq_zero_of_le` (statements).
- `Init/Notation.lean`: the notations `¬`, `∣` and `∧` with their precedences
  (read).
- `Lean/Elab/Extra.lean`: the module documentation of the elaborator for
  arithmetic operators (read).

## Findings

### Row 1: the result page's Statement section

`Erdos361.Final.erdos361_unconditional` states each sentence faithfully.

- "For real $c>0$ and an integer $n\ge1$ let $f_c(n)$ be the largest size
  …": faithful. It is `subsetSumAvoidanceNumber c n` for $n\ge1$.
- "The theorem states that for every fixed real $c>0$ … where
  $\Gamma_n(c)$ is explicit": faithful. It is `Erdos361Asymptotic`.
- "For $0<d\le\frac12$ put $M_n(d)=\max\{\ldots\}$": faithful. It is
  `mPrime n d` for $n\ge1$.
- "$q(n)$ is the least positive integer that does not divide $n$": faithful. It
  is `snd n` for $n\ge1$.
- "$p$ runs over the primes that do not divide $n$, and $P_p(d)=\ldots$":
  faithful. It is `stair`, `primeValues` and `primeEnvelope`. The added $0$ does
  not change the supremum.
- "$S(d)$ is the supremum over the integers $k\ge1$ …": faithful. It is
  `envelope`, with Lean's index $k$ standing for the claim's $k+1$.
- The three cases of $\Gamma_n(c)$: faithful, endpoints included. It is
  `finalMainTerm`.
- "The limit is taken for each $c$ separately": faithful. The quantifier on $c$
  is outside the limit.
- "The theorem gives no rate of convergence, no uniformity in $c$ and no exact
  value of $f_c(n)$": true of the target.

### Row 2: the claim page's Claim paragraph

`Erdos361.Final.erdos361_unconditional` states the paragraph faithfully. The
words "prove in Lean" and the authors' names are outside this review.

- "$f_c(n)/n-\Gamma_n(c)\to0$ as $n\to\infty$ for each fixed real $c>0$, where
  $f_c(n)$ is the maximum in Problem 361": faithful. The Lean maximum is the
  maximum of the problem's Statement.
- "For $0<d\le1/2$, $\Gamma_n(d)$ is the largest of $d/q$, the prime score and
  the interval score": faithful.
- The sentences that define $q$, the prime score and the interval score:
  faithful, as in Row 1. The division by $p$ may be read on each term or on the
  sum. The two readings are equal.
- "For $1/2<c<1$, $\Gamma_n(c)=c-1/2+\Gamma_n(1-c)$, and for $c\ge1$,
  $\Gamma_n(c)=c-1/2$": faithful. In the second range $0<1-c<\frac12$, so
  $\Gamma_n(1-c)$ is `mPrime n (1 - c)`.

### Row 3: the Covers paragraph, sentence by sentence

- **C1.** "A partial answer to Problem 361." Survives. The Statement asks two
  things: the size of the largest $A$, and whether it depends on $n$ in an
  irregular way, which the Formulation reads as whether $f_c(n)/n$ fails to
  converge. The target answers the first to leading order for every fixed
  $c>0$. Of the second it settles $c\ge1$, where $f_c(n)/n\to c-\frac12$, and
  it states nothing for $0<c<1$. So the target answers the Statement in part.
  It is not a full answer, and it is not an answer to a variant: the extremal
  function is the Statement's own.
- **C2.** "It gives the leading term of $f_c(n)$ at every fixed real $c>0$."
  True of the target: $f_c(n)=\Gamma_n(c)\,n+o(n)$, and for fixed $c$ the factor
  $\Gamma_n(c)$ is bounded below by a positive number that does not depend on
  $n$.
- **C3.** "The error is $o(n)$ for each fixed $c$, with no rate stated, and no
  exact value of $f_c(n)$ is given." True of the target.
- **C4.** "By the theorem $f_c(n)/n$ converges exactly when $\Gamma_n(c)$ does."
  True, for each fixed $c>0$: if the difference of two sequences tends to zero,
  one converges exactly when the other does, and to the same limit.
- **C5.** "The theorem does not itself say for which $c$ that happens." Not
  false, but imprecise at $c\ge1$. There $\Gamma_n(c)=c-\frac12$ does not depend
  on $n$, and the target itself reads $f_c(n)/n\to c-\frac12$. For $0<c<1$ the
  sentence is accurate: the target states neither convergence nor divergence
  there. Read as "the theorem does not determine the set of such $c$", the
  sentence is true. Read as "the theorem settles convergence for no $c$", it
  would be false at $c\ge1$. The reviewer takes the first reading and proposes
  this replacement for the sentence:

  > For $c\ge1$ the theorem itself gives $f_c(n)/n\to c-1/2$, since
  > $\Gamma_n(c)=c-1/2$ does not depend on $n$; for $0<c<1$ it does not itself
  > say whether $\Gamma_n(c)$ converges.

  What follows for the page is the grader's ruling.

One remark on scope, outside the claim. At $c=\frac12$ the target and the exact
values of $\Gamma_n(\frac12)$ under "Strongest attack" together give that
$f_{1/2}(n)/n$ does not converge. That would answer the second question at one
$c$. It is a consequence the supplied text does not state. Under the rules a
stronger reading of a corollary is a new claim with its own verification, so it
does not change the finding on C1.

### Row 4: `Erdos361.Final.exists_nondivisor`

Faithful to its use. The theorem says that every natural $n\ge1$ has a positive
natural $q$ with $q\nmid n$. That is the existence that the definition of the
least nondivisor needs. The theorem does not assert that $q$ is least. `snd`
takes the least one with `Nat.find`, and a least one exists as soon as one
exists. The hypothesis $0<n$ is needed, since every natural divides $0$. It is
satisfiable, and the conclusion has content: for $n=1$ it gives a $q\ge2$. In
`Challenge.lean` the theorem carries a full proof term, the same text as in the
development.

## Verdict and grading

**Verdict: refutation-failed.**

Each of the two targets states its part of the claim faithfully: the same
extremal function as the problem's maximum, the same least nondivisor, the same
prime score and interval score, the same three ranges of $c$ with the same
endpoints, the same order of quantifiers and the same limit. The development's
statement files define each name by the same text as `Challenge.lean`. The
scope "partial" survived the attack from both sides. No sentence of the Covers
paragraph was shown false of the targets. One sentence, C5, is imprecise at
$c\ge1$, and an exact replacement is given under Row 3. If the grader reads C5
as denying that the theorem settles convergence for any $c$, then that one
sentence is false at $c\ge1$, and the finding is that the target is sound and
the sentence needs the replacement.

**Limitations.**

- The proofs were not reviewed. Whether the kernel accepts the development's
  proof of the type `Challenge.lean` writes is a separate record's finding.
- No Lean was run. How each expression elaborates is read from the source, from
  the Mathlib and core declarations listed under Premises, and from the
  documented behaviour of the elaborator.
- For the development's own files the finding is identity of text. The read set
  shows neither the elaboration context of `Statement.lean` nor the import path
  from `Main.lean` to it.
- The review covers the supplied text only: the result page's Statement section,
  the Claim paragraph and the first paragraph of the Covers. The rest of the two
  pages was not supplied.
- The Formulation's reading of "irregular" is taken as the page gives it. What
  the Formulation says about its sources was not checked.
- The values of $\Gamma_n(\frac12)$ and the consequence drawn from them are the
  reviewer's own. The claim does not assert them and no kernel checked them.
- The finite computations test conventions and units. They are no evidence for
  the limit. For small $c$ they cannot even probe the upper side at these $n$: a
  set of total sum below $n$ avoids $n$, which makes $f_c(n)$ at least about
  $\sqrt{2n}$, more than $n\,\Gamma_n(c)$ when $n$ is small.

The grading of this report is the grader's.

## Support files

Both programs are in `evidence/verify/statement_fidelity/util/`. They were run
with Python 3.9.6 on 2026-12-22 (UTC), each by its path. The commands below are
written from the repository root.

### `evaluate_definitions.py`

It mirrors `stair`, `snd`, `gamma` with `intervalMass`, `AvoidsSubsetSum` and
`maxSubsetSumAvoidingCard` term by term, with Lean's conventions written out,
and compares them with the claim's formulas: closed forms derived by hand for
the two scores, and a branch-and-bound search for the extremal number. It then
evaluates the main term exactly, with cutoffs that it certifies or else raises
on, and probes small $n$. It reads no input and takes about seven seconds.

```sh
python3 -I library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/util/evaluate_definitions.py
```

It exited with status 0 and printed:

```text
PASS  prime score: Lean stair equals the claim's P_p(d), primes < 200, 0 < d ≤ 1/2  [4140 cases]
PASS  prime score: Lean stair equals the literal sum j = 0..p-2
PASS  prime score: mutants (j/p, j from 1, division by p-1) are detected
PASS  prime score: 0 < P_p(d) ≤ d/2 on the grid (set bounded, the added 0 is idle)
PASS  prime score: P_2(d) = d/2
PASS  prime score: stair at p = 0 and p = 1 is 0 (junk indices, never prime)
PASS  interval score: Lean mass at index k equals the claim's at k+1, k < 60, 0 < d ≤ 1/2  [5400 cases]
PASS  interval score: the unshifted index is detected as different
PASS  interval score: 0 ≤ mass ≤ d for d up to 4 (range bounded, toReal finite)
PASS  interval score: hand instances
PASS  interval score: merged measure on [0, 3] at the Lean index 1
PASS  interval score: S(1/2) = 1/6, cutoff certified  [tail bound 0.125624]
PASS  least nondivisor: Lean snd equals q(n), 1 ≤ n ≤ 20000
PASS  least nondivisor: snd 0 = 0 (junk value)
PASS  least nondivisor: q(n) ≥ 2, and q(n) = 2 exactly for odd n
PASS  extremal number: literal Finset.sup equals the search, N ≤ 8, 1 ≤ n ≤ 12
PASS  extremal number: value 0 at n = 0 (no set avoids the empty sum)
PASS  extremal number: a set containing n never avoids (singleton sums count)
PASS  extremal number: hand values f(N=4,n=4) = 2, f(N=6,n=3) = 4
PASS  main term: Γ_n(1/2) = 1/4 for odd n and 1/6 for even n, n ≤ 2000
      c = 1/4: Γ_n(c) takes 4 value(s) for n ≤ 1000: 1/20, 1/16, 1/12, 1/8
      c = 1/3: Γ_n(c) takes 3 value(s) for n ≤ 1000: 1/12, 1/9, 1/6
      c = 2/5: Γ_n(c) takes 4 value(s) for n ≤ 1000: 1/10, 11/100, 2/15, 1/5
      c = 1/2: Γ_n(c) takes 2 value(s) for n ≤ 1000: 1/6, 1/4
      c = 3/5: Γ_n(c) takes 4 value(s) for n ≤ 1000: 1/5, 21/100, 7/30, 3/10
      c = 3/4: Γ_n(c) takes 4 value(s) for n ≤ 1000: 3/10, 5/16, 1/3, 3/8
      c = 1: Γ_n(c) takes 1 value(s) for n ≤ 1000: 1/2
      c = 3/2: Γ_n(c) takes 1 value(s) for n ≤ 1000: 1
PASS  main term: constant c - 1/2 for c ≥ 1
PASS  main term: ranges meet at c = 1/2
PASS  main term: Γ_n(c) = c - 1/2 + Γ_n(1 - c) for 1/2 < c < 1
      c = 1/3: f_c(n) - n Γ_n(c) over 1 ≤ n ≤ 48 lies in [-0.222, 5.000]
      c = 1/2: f_c(n) - n Γ_n(c) over 1 ≤ n ≤ 40 lies in [-0.750, 2.333]
      c = 3/4: f_c(n) - n Γ_n(c) over 1 ≤ n ≤ 28 lies in [-0.875, 1.800]
      c = 1: f_c(n) - n Γ_n(c) over 1 ≤ n ≤ 24 lies in [-0.500, 0.000]
      c = 3/2: f_c(n) - n Γ_n(c) over 1 ≤ n ≤ 20 lies in [-1.000, 0.000]
PASS  small-n probe: f_c(n) ≥ n Γ_n(c) - 1 for every tested c and n  [least gap -1.000]
PASS  small-n probe: f_c(n) ≤ n Γ_n(c) + 1 for the tested c ≥ 1  [largest gap 0.000]
PASS  small-n probe: the wrong constant 1/4 at even n, c = 1/2, is detected  [excess 2.000]
PASS  small-n probe: a wrong constant 1/3 at c = 1 is detected  [gap 4.000]
ALL CHECKS PASSED
```

The positive gaps at $c=\frac13$, $\frac12$ and $\frac34$ are the lower-order
effect named in the last limitation. They are not a defect of the statement.

### `compare_statement_text.py`

It removes comments, splits each file into declarations, keys them by full name
and compares tokens. For the main target it compares the statement and reports
the proof text. With `--self-test` it changes one token of `stair` in memory and
requires the comparison to fail. Its second argument is the root of an extracted
copy of `dyzz/erdos-361` at the commit named above, written `<tree>` here.

```sh
python3 -I library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/verify/statement_fidelity/util/compare_statement_text.py --self-test library/integer_sequences/zhuang_et_al_2026_asymptotic_formula_subset_sums_avoiding_prescribed_value/evidence/assets/statement_fidelity/Challenge.lean <tree>
```

It exited with status 0 and printed:

```text
SAME TEXT          Erdos361.W0Contract.intervalMass  <-  E361/Erdos361/W0/Contract.lean
SAME TEXT          Erdos361.W0Contract.gamma  <-  E361/Erdos361/W0/Contract.lean
SAME TEXT          Erdos361.W0Contract.envelope  <-  E361/Erdos361/W0/Contract.lean
SAME TEXT          Erdos361.Final.AvoidsSubsetSum  <-  E361/Erdos361/Model/Final/Statement.lean
SAME TEXT          Erdos361.Final.«instance (n : ℕ) (A : Finset ℕ) : Decidable (AvoidsSubsetSum n A)»  <-  E361/Erdos361/Model/Final/Statement.lean
SAME TEXT          Erdos361.Final.maxSubsetSumAvoidingCard  <-  E361/Erdos361/Model/Final/Statement.lean
SAME TEXT          Erdos361.Final.subsetSumAvoidanceNumber  <-  E361/Erdos361/Model/Final/Statement.lean
SAME TEXT          Erdos361.Final.fNorm  <-  E361/Erdos361/Model/Final/Statement.lean
SAME TEXT          Erdos361.Final.exists_nondivisor  <-  E361/Erdos361/Model/Final/Statement.lean
SAME TEXT          Erdos361.Final.snd  <-  E361/Erdos361/Model/Final/Statement.lean
SAME TEXT          Erdos361.Final.stair  <-  E361/Erdos361/Model/Final/Statement.lean
SAME TEXT          Erdos361.Final.primeValues  <-  E361/Erdos361/Model/Final/Statement.lean
SAME TEXT          Erdos361.Final.primeEnvelope  <-  E361/Erdos361/Model/Final/Statement.lean
SAME TEXT          Erdos361.Final.mPrime  <-  E361/Erdos361/Model/Final/Statement.lean
ONLY IN CHALLENGE  Erdos361.Final.finalMainTerm._proof_1: theorem finalMainTerm._proof_1 : Nat.AtLeastTwo (1 + 1)
SAME TEXT          Erdos361.Final.finalMainTerm  <-  E361/Erdos361/Model/Final/Statement.lean
SAME TEXT          Erdos361.Final.ErrorTendsToZero  <-  E361/Erdos361/Model/Final/Statement.lean
SAME TEXT          Erdos361.Final.Erdos361Asymptotic  <-  E361/Erdos361/Model/Final/Statement.lean
SAME STATEMENT     Erdos361.Final.erdos361_unconditional  <-  CoreJia/Erdos361/Main.lean  (proof text differs)
development declarations with no counterpart in the challenge file:
                   Erdos361.Final.AvoidsRepeatedSum  (E361/Erdos361/Model/Final/Statement.lean)
                   Erdos361.Final.envelope_le_mPrime  (E361/Erdos361/Model/Final/Statement.lean)
                   Erdos361.Final.gNorm  (E361/Erdos361/Model/Final/Statement.lean)
                   Erdos361.Final.mPrime_nonneg  (E361/Erdos361/Model/Final/Statement.lean)
                   Erdos361.Final.nondivisor_le_mPrime  (E361/Erdos361/Model/Final/Statement.lean)
                   Erdos361.Final.primeValues_bdd  (E361/Erdos361/Model/Final/Statement.lean)
                   Erdos361.Final.primeValues_nonempty  (E361/Erdos361/Model/Final/Statement.lean)
                   Erdos361.Final.repeatedAvoidanceCard  (E361/Erdos361/Model/Final/Statement.lean)
                   Erdos361.Final.snd_le  (E361/Erdos361/Model/Final/Statement.lean)
                   Erdos361.Final.snd_spec  (E361/Erdos361/Model/Final/Statement.lean)
                   Erdos361.Final.stair_le  (E361/Erdos361/Model/Final/Statement.lean)
                   Erdos361.Final.stair_le_mPrime  (E361/Erdos361/Model/Final/Statement.lean)
                   Erdos361.Final.stair_nonneg  (E361/Erdos361/Model/Final/Statement.lean)
                   Erdos361.W0Contract.Admissible  (E361/Erdos361/W0/Contract.lean)
                   Erdos361.W0Contract.W0  (E361/Erdos361/W0/Contract.lean)
                   Erdos361.W0Contract.prefixMass  (E361/Erdos361/W0/Contract.lean)
import, open and attribute lines:
                   Challenge.lean: public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
                   Challenge.lean: public import Mathlib.MeasureTheory.Measure.Typeclasses.Finite
                   Challenge.lean: public import Mathlib.Algebra.Order.BigOperators.Group.Finset
                   Challenge.lean: public import Mathlib.Topology.Algebra.InfiniteSum.Basic
                   Challenge.lean: public import Mathlib.Analysis.SpecificLimits.Basic
                   Challenge.lean: public import Mathlib.Data.Nat.Prime.Basic
                   Challenge.lean: open MeasureTheory
                   Challenge.lean: open Filter Set
                   Challenge.lean: open scoped BigOperators Topology
                   Challenge.lean: open Erdos361.W0Contract
                   Challenge.lean: attribute [local instance] finalMainTerm._proof_1
                   E361/Erdos361/W0/Contract.lean: public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
                   E361/Erdos361/W0/Contract.lean: public import Mathlib.MeasureTheory.Measure.Typeclasses.Finite
                   E361/Erdos361/W0/Contract.lean: public import Mathlib.Algebra.Order.BigOperators.Group.Finset
                   E361/Erdos361/W0/Contract.lean: public import Mathlib.Topology.Algebra.InfiniteSum.Basic
                   E361/Erdos361/W0/Contract.lean: open MeasureTheory
                   E361/Erdos361/Model/Final/Statement.lean: public import Erdos361.W0.Foundations
                   E361/Erdos361/Model/Final/Statement.lean: public import Mathlib.Analysis.SpecificLimits.Basic
                   E361/Erdos361/Model/Final/Statement.lean: public import Mathlib.Data.Nat.Prime.Basic
                   E361/Erdos361/Model/Final/Statement.lean: open Filter Set
                   E361/Erdos361/Model/Final/Statement.lean: open scoped BigOperators Topology
                   E361/Erdos361/Model/Final/Statement.lean: open Erdos361.W0Contract Erdos361.W0Foundations
                   CoreJia/Erdos361/Main.lean: public import Erdos361.Paper.Main
                   CoreJia/Erdos361/Main.lean: public import Erdos361.Axioms.Check
declarations that differ or are unmatched: 0
self-test: one token of `stair` changed in memory: detected
```
