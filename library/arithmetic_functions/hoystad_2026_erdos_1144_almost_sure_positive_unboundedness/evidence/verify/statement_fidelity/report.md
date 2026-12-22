---
name: arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/evidence/verify/statement_fidelity/report
title: "Problem 1144 • Whole-statement fidelity review"
desc: |
  Review for Problem 1144. The graded statement review covers the full Problem
  1144 Statement and the claim, plus the statement and definitions in the
  proposed result page `erdos1144.md`. The comparison concerns the almost sure
  infinite positive limsup of the normalized sums of the completely
  multiplicative random sign function.
created: 2026-12-22T05:15:56Z
updated: 2026-12-22T05:15:56Z
---

# Problem 1144 • Whole-statement fidelity review

***

## Subject and independence

**Independent adversarial reviewer, GPT-6.** Examined 2026-12-22 at 04:46:59 UTC.
I had a fresh context and no role in the source proof, comparison file or result
page. I tested whether the selected declaration expresses the full affirmative
answer under the random completely multiplicative sign convention. This is the
statement review in `docs/verification.md`, “A separate Lean formalization”,
items 5 and 7. The reasoning below is mathematical and requires no computation.

The source card directory is
`library/arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/`.
The following dates are UTC on 2026-12-22.

- At 04:05:38 the problem Statement in
  `wiki/problems/arithmetic_functions/E1144/_index.md` lines 25–33 and the Claim
  in `wiki/problems/arithmetic_functions/E1144/claims/2026_09_06_hoystad.md`
  lines 32–38 were frozen.
- At 04:37:08 the proposed result `erdos1144.md` lines 1–30 under the card
  was frozen, including its explanation of the Lean definitions.
- At 04:45:50 the card's `evidence/assets/comparator/Challenge.lean` and
  `evidence/assets/comparator/comparator.json` were frozen. The latter selects
  only `Erdos.Problem1144.erdos1144` in `Erdos.Problem1144.Final` for comparison
  with module `Challenge`.

I read the supplied subject and verification guide, the frozen problem and
claim excerpts, the proposed page excerpt, the comparison file and its
configuration. I used the frozen text unchanged. I received no excluded
communications or author context and consulted no outside materials, prior
reviews, live checkout or proof. I did not build or execute any Lean code.

The subject attributes the declarations to the card's
`evidence/assets/erdos_1144_formalization.tar.gz` from `saasom/Erdos1144`
with toolchain `leanprover/lean4:v4.30.0-rc2`. Its locators under
`Erdos/Problem1144/` are `Model.lean` lines 20, 27–29, 32–34, 37–38, 61–62,
120–121 and 128–129, `Statistics.lean` lines 10–11 and 41–42, `Targets.lean`
lines 14–15, 35–36 and 39–40, and `Final.lean` line 266. These are supplied
locators. The archive, original line locations and equality with the compiled
solution were outside this review.

## Restatement

On a product of independent fair Boolean coordinates indexed by all natural
numbers, put a real sign at each prime according to its bit. For positive
integers multiply these signs with multiplicity in the prime factorization,
taking the value 1 at 1. For almost every sequence of bits, for every real
threshold and every positive integer cutoff, some integer at or beyond the
cutoff has the sum from 1 through that integer, divided by its positive square
root, at least the threshold. The witness may depend on the sequence, threshold
and cutoff. There is no further hypothesis.

## Clause comparison and weakest steps

### 1. The law on prime signs

`Challenge.lean` lines 24–38 match the proposed page lines 1–2 and 11–14.
`Omega` includes 0, 1 and composite indices. In `coin` the halves are taken
in the extended nonnegative reals. Each singleton gets mass one half from
its own Dirac measure and zero from the other. Their sum is one, as required
by `coin_isProbabilityMeasure`. The law `mu` uses `Measure.infinitePi` with the
same law at every index. For distinct primes $p_1,\ldots,p_k$ and prescribed
signs, `eps` selects exactly one bit per prime (true for $+1$, false for $-1$).
The product cylinder thus has mass $2^{-k}$. All unused coordinates contribute
mass one. This gives the required joint law even though the sample spaces
differ. Step 3 checks measurability of the event to which the law is applied.

### 2. The arithmetic function and its sums

Lines 40–47 match page lines 2–4, 15–17 and 19. For $m\ge1$ let $v_p(m)$ be
the exponent in its prime factorization. The filter in `sfKernel` selects from
`primeFactors` exactly the primes whose `factorization` exponent is odd.
Each sign squares to one, so the finite product defining `f` equals
$\prod_{p\mid m}\varepsilon_p^{v_p(m)}$. It gives the specified sign at each
prime and the empty product 1 at 1. Adding exponents gives
$f(ab)=f(a)f(b)$ even when the factors share primes. Conversely any completely
multiplicative extension must have these values by unique factorization.
In the problem itself $f(1)=1$ also follows from $f(p)=f(1)f(p)\ne0$.

Two possible substitutions fail direct tests. A squarefree-supported function
would vanish at $p^2$, where this product is 1. A product using all distinct
prime divisors would include the $p$ sign at $p^2q$ for distinct primes, where
this one gives only the $q$ sign. The sum `S` uses `Finset.Icc 1 N`, which
counts each positive integer through the endpoint once. It never
evaluates $f(0)$.

### 3. The tail event and normalization

Lines 52–53 and 58–62 match page lines 4–9 and 20–30. The lower-case theorem
has precisely type `Erdos1144`. The `∀ᵐ` encloses both the real threshold
and the frequency condition. On the naturals, `∃ᶠ N in atTop` negates eventual
failure, hence means that every tail $N\ge N_0$ contains a witness. With
$M=N+1$ these are exactly all tails $M\ge N_0+1$ of the positive integers.
In `normSum` both numerator and denominator use that same $M$. The cast
precedes `Real.sqrt`, so the divisor is positive, including at $N=0$.

Write $x_M=S(M)/\sqrt M$. If every tail meets every weak threshold $A$, then
taking $A=B+1$ puts a value strictly above any real $B$ in each tail. Every
tail supremum in the extended reals is therefore $+\infty$, and so is their
infimum. Conversely, if the limsup is $+\infty$, a tail missing $A$ would
have supremum at most $A$, a contradiction. The sign and the direction of
the inequality matter. Arbitrarily large negative excursions alone would
not suffice.

The same event is
$$
\bigcap_{k\in\mathbb N}\ \bigcap_{L\ge1}\ \bigcup_{M\ge L}
\{x_M\ge k\},
$$
where $L,M$ are integers. Natural thresholds are cofinal in the reals.
Each inner event depends only on finitely many prime bits up to $M$. Thus the
event is measurable in the prime coordinates, and its probability transfers
under the projection in step 1. This checks the single common exceptional set
without taking an uncountable union of null sets.

Even a real-cutoff reading of the problem gives the same positive unboundedness.
At $t\ge1$ with $m=\lfloor t\rfloor$ the ratio is $x_m\sqrt{m/t}$. Any positive
exceedance transfers to $m$, with $m$ arbitrarily large as $t$ grows. The
reverse direction uses integer cutoffs directly.

## Strongest attack

I tried to separate the two laws by an event sensitive to extra bits or to a
threshold chosen after the sample. Agreement of individual prime marginals
would leave room for dependence, and separate exceptional sets for all real
thresholds could cover the sample space. The finite joint cylinder calculation,
the countable description of the event using only prime bits, and the outer
almost-everywhere binder rule out both failures. No independence of the
composite values or of different sums is used.

I also checked whether the target secretly restricts the index to squares.
Lines 49–50 define `Y` as $S((r+1)^2)/(r+1)$, the normalized sum on positive
squares. Lines 55–56 define `SquareTarget` with the same almost-sure and
threshold quantifiers on that subsequence. Neither is referenced by
`Erdos1144` or selected separately. The proposed page omits neither a
restriction nor a premise by leaving these auxiliaries out.

## Checklist

- **Quantifiers and scope — match.** One probability-one event covers all
  thresholds and all tails. There is no claim for every sample or eventual
  lower bound. No density exception is discarded.
- **Circularity — clear for the comparison.** Both directions follow from the
  definitions. No induction, termination assumption or truth of the target is
  used in establishing equivalence.
- **Model and convention changes — match.** Projection and the exponent
  identity give the actual joint law and extension. No averaged model enters.
- **Finite and statistical overreach — absent.** The cylinder argument holds
  for arbitrary finite sets. No samples, heuristics or finite tests establish
  the infinite conclusion.
- **Uniformity — match.** The bound on the index is a lower cutoff. No common
  witness, uniform rate or exchange of limits is assumed.
- **Extremal conclusions — match.** Tail suprema concern the signed ratio in
  its original units. No finite term must attain infinity.
- **Consequences and composition — match.** The result, claim and affirmative
  answer follow from the same event in both directions. No extra inventory,
  boundedness hypothesis or subsidiary theorem is required.
- **Computation — inapplicable.** There is no numerical enclosure, iteration
  cap or test harness in this comparison.
- **Reproduction — inapplicable.** No computational result, cached gate or
  rerun claim is evidence for this verdict.
- **Source and verdict fidelity — match within scope.** The page's mathematical
  descriptions agree with the frozen comparison text. No previous ruling is
  invoked. The source-file coordinates remain supplied metadata.

## Premises and limits

I used ordinary mathematical meanings of the imported Mathlib operations,
including the product probability measure, natural prime factorization,
inclusive finite intervals, almost-everywhere and frequency filters. The
comparison file imports only Mathlib. No local ledger result, external research
theorem, prior acceptance or batch dependency supplies a premise. The
definitions make sense independently of the proposed theorem.

The configuration lists no separately selected definitions and permits
`propext`, `Quot.sound` and `Classical.choice`. This says nothing about which
axioms a proof uses. The comparison proof is a `sorry` placeholder. This
review does not certify elaboration, proof correctness, axiom use, replay,
or identity of definitions in the solution. In particular the attribution to
`Final.lean` line 266 agrees with the supplied locator and the type in the
challenge, but requires source inspection to verify the line itself.

## Verdict and grading

**Statement fidelity — refutation-failed.** The selected type matches the
proposed result and its mathematical explanation. **Coverage — full.** It is
equivalent to the frozen Claim and answers the entire Problem 1144 Statement
affirmatively. No correction to the mathematics is needed. A distinct grader
must assess this report. The proof and its replay require separate evidence.
