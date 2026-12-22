---
name: arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/erdos_824/report
title: "Problem 824 — statement fidelity"
desc: |
  Independent comparison of the proposed Problem 824 result, claim
  and problem with the selected Lean statement.
created: 2026-12-22T04:48:32Z
updated: 2026-12-22T04:48:32Z
---

# Problem 824 — statement fidelity

***

## Subject and independence

**Scope.** I tried to refute the equivalence of the selected challenge
proposition with each of the proposed source result, the claim's mathematical
assertion and the affirmative answer to the problem under its supplied
formulation. This is a whole-statement review under item 5 of “A separate Lean
formalization” in `docs/verification.md`. The challenge itself states the
selected theorem, so item 7 requires no substitute statement or configuration.

**Reviewer.** Independent mathematical reviewer, GPT-6, in a fresh context.
The packet was frozen at 2026-12-22 04:36:54 UTC and examined on
2026-12-22 at 04:38 UTC. I had no role in writing the source, challenge,
claim, proposed result or extraction, and had done no prior work using the
result. The only allowed subject material was the frozen packet. I read
`subject.md`, `Challenge.lean`, `comparator.json`, `NOTICE` and the supplied
`verification.md`. I saw the filename of `LICENSE` only. I used the frozen
text as supplied and left the inputs unchanged. No private mathematical
context, prior verdict, outside search, communication about the mathematics
or other excluded material reached me.

**Exact inputs.** The following locators are supplied by the extraction.

- `wiki/problems/arithmetic_functions/E0824/_index.md`, lines 27–38,
  Statement and Formulation.
- `wiki/problems/arithmetic_functions/E0824/claims/2026_10_14_xu.md`,
  lines 35–45, Claim.
- `library/arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/erdos_824.md`,
  proposed Statement, frozen excerpt lines 1–16. Coverage is of that text.
- Under that library card, `evidence/assets/erdos_824_formalization.tar.gz`
  is the identified source snapshot. I read the supplied copies of its
  `Challenge.lean` (module `Challenge`, definition `Erdos824.h` lines 14–16
  and theorem `Erdos824.erdos_824` lines 18–19) and `comparator.json`.
  That configuration selects exactly this theorem and definition against
  solution module `Erdos824`. The extraction locates the solution theorem
  at `Erdos824/Theorem.lean` lines 17–18 and names `lean-toolchain`
  (Lean v4.34.1), `lake-manifest.json` and `lakefile.lean` at the tree root.
  I did not inspect those files, the archive itself or the solution module.

The independent argument and hand checks are below. There is no computational
leg or independent code.

## Restatement

For each natural number $n$, count once each pair of positive integers
$(a,b)$ with $a<b<n$, greatest common divisor one, and the same sum of
positive divisors, including the number itself. Write this count as $H(n)$.
For each real $e>0$ there exists a natural $N=N(e)$ such that every
natural $n\ge N$ satisfies
$$
  H(n)>n^{2-e}
$$
in real arithmetic. There are no further assumptions. The problem asks for
this bound eventually in a real variable as well. Its formulation fixes the
meaning of the little-oh notation.

## Weakest steps

### 1. Recovering exactly the counted objects

At input $n$, the product in `h` consists of pairs of naturals satisfying
$1\le a<n$ and $1\le b<n$. Intersecting with $a<b$ gives
$1\le a<b<n$. Conversely that chain supplies both interval memberships.
Every positive integer here has a unique natural representative. Coprimality
of those representatives is exactly the positive-integer gcd condition.
For positive $m$, `ArithmeticFunction.sigma 1 m` sums $d^1=d$ over
the positive divisors of $m$. Thus the remaining two conjuncts impose
precisely the other two conditions of each excerpt. Taking the cardinality
of the filtered finite set counts each eligible pair once. Distinct pairs
sharing a sum remain distinct. Reversal and the diagonal are excluded.

For $n=0,1$ the interval is empty. For $n=2$ only the diagonal could
occur before filtering. For $n=3$ the only increasing pair has sums 1 and 3.
The input zero never reaches the divisor test. The pair $(6,11)$ has sums
$1+2+3+6=1+11=12$ and gcd one. It is absent at 11 and counted once at 12.
Counting proper divisors would lose it. At 56 the pair $(30,55)$ passes
the range and equality tests since both sums are 72, but its gcd is 5.
These are tests of the reading, independent of any eventual growth assertion.

### 2. Recovering the quantifiers and strict bound

The positivity implication sits inside the universal real binder. For each
admissible $e$, a set belongs to `Filter.atTop` on the naturals exactly
when it contains a tail. Indeed finitely many lower bounds combine
to their maximum (zero for no bounds), and every tail is a basic set.
Thus every $n\ge N(e)$ must work. There is no common threshold over all
$e$, no choice of $e$ varying with $n$ in this assertion and no allowance
for infinitely many exceptions for fixed $e$. The real exponent $2-e$
uses real subtraction. Both the base and the finite count are cast to the
reals, and the power is strictly less than the count. At $e=2$ this
requires more than one pair eventually. At $e>2$ the exponent is negative.
Raising $N$ to $\max(N,2)$ removes all issues
at zero and supplies a positive integer threshold. The integers at or above it
are precisely the corresponding naturals. Conversely any positive integer
threshold supplies a natural tail. This proves equivalence with the proposed
source result and the claim's displayed assertion in both directions.

### 3. Recovering the real-variable problem

For real $t\ge2$, set $n=\lceil t\rceil$. For integer $b$,
$b<t$ holds exactly when $b<n$, because $n-1<t\le n$.
This includes integral $t$, where an upper endpoint equal to $t$ must
still be excluded. Hence the real count is $H(n)$. Given $e>0$, take
$u=\min(e,1)$ and $t\ge\max(2,N(u))$. Then
$$
 H(n)> n^{2-u}\ge t^{2-u}\ge t^{2-e}.
$$
The first comparison of powers uses $2-u\ge1$. The next uses $t>1$.
The strict inequality survives. Restricting a real tail to natural arguments
and rounding its threshold up proves the converse.

For the formulation's growth interpretation, there are $k=\lceil t\rceil-1<t$
positive integers below $t>0$, so at most $k(k-1)/2<t^2$ increasing
pairs. At zero the strict upper bound would fail, which is immaterial to
the asymptotic statement. For large $t$, the lower bound with $e=1$
makes the count positive. Its logarithm divided by $\log t$ lies eventually
above $2-e$ for every $e>0$ and below 2, hence tends to 2. Conversely
this limit gives each strict eventual lower bound. Even a literal vanishing
loss in the exponent can be taken as 2 minus that ratio plus $1/\log t$,
making the lower power strictly smaller than the count.

## Strongest attack

I tried to break the real-variable implication between consecutive integers.
For example, at $t=11.5$ and $e=3$, the natural power is $1/12$,
which is smaller than the real power $1/11.5$. The same reversal occurs
at arbitrarily large half-integers. Equality of counts alone
does not give the usual increasing-power comparison here. The argument in
step 3 uses a different permitted exponent with its own threshold. This
works for the entire family, including $e>2$. I also tested a reading
with one threshold for all positive losses. At a fixed large integer $n$,
letting $e$ decrease to zero would force $H(n)\ge n^2$, impossible by
the pair count. Neither the binder order nor any of the three excerpts
requires this stronger assertion.

## Checklist

- **Quantifiers and scope — matched.** Every positive real loss, then the
  entire corresponding tail. No almost-all substitution, omitted exceptional
  set or replacement of a limit by a limit superior. Steps 1–3 handle small
  inputs and strict endpoints.
- **Circularity — absent in the equivalence.** Each direction assumes only
  its stated starting proposition. No induction, termination argument or
  assumed solution enters the translation.
- **Model and convention changes — justified.** The pair bijection, positive
  divisor convention and ceiling argument give entailments in both directions.
  No average, relaxation, model-class extension or syntactic analogy is used.
- **Finite and statistical overreach — absent.** The examples distinguish
  candidate definitions. No finite sample, independence assumption,
  probability estimate or heuristic establishes an asymptotic claim.
- **Uniformity — matched.** The real threshold depends on $e$ through
  $N(\min(e,1))$. No uniform threshold, exchange of limits or extrapolation
  from a finite family is needed.
- **Extremal conclusions — inapplicable.** No attained optimum, supremum
  or sharp constant is claimed. The exponent interpretation follows directly
  in logarithmic coordinates in step 3.
- **Consequences and composition — matched.** The upper bound for positive
  arguments, growth interpretation and real extension were checked separately.
  Positivity, integrality and the threshold dependence are retained throughout.
  There is no inventory assumption or missing theorem in this transfer.
- **Computation — inapplicable.** This is a mathematical reading. There is no
  numerical enclosure, capped routine, executable test or failure exit to audit.
  The examples in step 1 would detect endpoint, multiplicity, divisor or gcd
  changes.
- **Reproduction — inapplicable.** No run, cached gate, receipt, rerun command
  or reported check count supports the semantic verdict.
- **Source and verdict fidelity — matched within scope.** Each mathematical
  comparison uses the exact supplied excerpt. No verifier ruling is quoted
  or inferred. A proof claim and its historical attribution are outside this
  comparison. The verdict is written in full below.

## Premises

No local claim or external literature theorem is consumed as a premise.
There is no ledger dependence, pending standing or batch order. The
definitions are meaningful independently of the asserted lower bound by
finiteness of the intervals and of the positive divisor sets. I assume
the usual Lean and Mathlib interpretations of the interval, product,
filter, cardinality, natural coprimality, divisor power sum, eventuality,
casts and real powers spelled out above. I read their uses in the challenge,
without inspecting the imported library or elaborated terms. I rely on the
packet for the provenance of the copies and excerpts. I did not independently
compare another formal-conjectures file or inspect any literature proof.

## Verdict and grading

The verdict on statement equivalence is **refutation-failed**. The selected
challenge type matches the proposed source result and the mathematical claim. It gives
the **full affirmative answer** to Problem 824 under its supplied formulation.
No additional hypothesis or weaker range was found.

The challenge body is a `sorry` placeholder. The configuration identifies
the target but cannot establish that the solution proves it or uses identical
definitions. Build, comparison, axiom audit, kernel replay and proof validity
are outside this review. A distinct grader must judge the report and its
independence. No grade or acceptance is asserted here.
