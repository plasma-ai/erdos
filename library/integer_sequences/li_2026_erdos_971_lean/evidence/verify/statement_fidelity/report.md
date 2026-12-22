---
name: integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/report
title: "Problem 971 — whole-statement fidelity review"
desc: |
  Review of statement fidelity for Problem 971.
created: 2026-12-22T04:34:10Z
updated: 2026-12-22T04:34:10Z
---

# Problem 971 — whole-statement fidelity review

***

## Subject

Independent mathematical reviewer (GPT-6), in a fresh context with no role
in writing the claim, comparison statement or solution. The subject was
frozen on 2026-12-22 at 03:54:18 UTC and examined on 2026-12-22 at 04:00 UTC.
This review tests whether the entire selected proposition gives the
affirmative answer to Problem 971, counting distinct reduced residue classes
and using the natural logarithm. The independent derivations are below.

- Problem statement in `wiki/problems/integer_sequences/E0971/_index.md`,
  lines 25–32, and claim in
  `wiki/problems/integer_sequences/E0971/claims/2026_09_28_li.md`,
  lines 34–37, as extracted in `subject.md`, lines 21–37.
- Source-card assets `evidence/assets/comparator/Challenge.lean`, lines 13–32,
  and `evidence/assets/comparator/comparator.json`, lines 2–13. The latter
  selects only `Erdos971.erdos_971` in `Erdos971.Main` against
  `Erdos971.Challenge`. Its empty list of separately selected definitions
  does not narrow this review. Both definitions reached by the type are
  examined below.
- The supplied provenance (`subject.md`, lines 7–19) places the solution
  at `Erdos971/Main.lean`, line 46, in
  `evidence/assets/erdos_971_formalization.tar.gz`, with
  `leanprover/lean4:v4.33.1`, `lean-toolchain`, `lakefile.toml` and
  `lake-manifest.json` at the project root. These are identifiers from the
  extraction. I did not examine the archive or build inputs.

## Independence

I read only the supplied frozen `subject.md`, `Challenge.lean`,
`comparator.json`, `LICENSE` and `verification.md` (the supplied copy of
`docs/verification.md`). The frozen inputs stayed unchanged. I received no
author reasoning, prior verdicts or other excluded material and did no
external research. This is a mathematical reading of the comparison
statement under “A separate Lean formalization”, items 5 and 7.

## Restatement

There exist real numbers $c>0$ and $C>0$ and a natural number $D$
such that every natural $d\ge D$ has at least $C\phi(d)$ distinct
representatives $0\le a<d$ with $\gcd(a,d)=1$ for which a prime
congruent to $a$ modulo $d$ exists and the smallest such prime exceeds
$T_d=(1+c)\phi(d)\log d$. We can take $D\ge 2$ by increasing it.

## Clause checks and weakest steps

1. **Quantifiers.** In `Challenge.lean`, lines 17 and 23–30,
   `erdos_971` asserts `Erdos971Statement` without arguments or hypotheses.
   The two positive real witnesses precede `∀ᶠ d in atTop`. The natural
   modulus type follows from `leastCongruentPrime` and the totient.
   Eventual truth on the naturals means the set of valid moduli contains
   an entire tail. Thus one cutoff works for both fixed witnesses, including
   on composite moduli. The implied positive constant in $\gg\phi(d)$
   can depend on the chosen $c$. Neither witness can vary with $d$.
   Conversely, the two constants and a cutoff in the claim supply exactly
   these witnesses and this tail.
2. **Count and threshold.** Lines 25–26 count the finite set of naturals
   below $d$ satisfying both predicates. Reduction modulo $d$ gives one
   representative in this range per class. For $d\ge2$, zero fails coprimality.
   Euler's totient counts all reduced classes. The count is compared in
   the reals, so even a fractional lower bound requires rounding up. For
   instance, a bound of $3/2$ requires two classes. The least prime,
   totient and argument of `Real.log` are read in the reals in the
   threshold comparison. Equality there fails, while equality at the
   count bound succeeds.
3. **Minimum and existence.** Lines 19–21 take the natural infimum of
   precisely the primes with the same remainder as $a$ modulo $d$.
   The prime may be $a$ itself. Well-ordering makes a nonempty set's
   infimum its attained minimum. The natural infimum of the empty set is
   zero, which cannot exceed $T_d>0$ on this tail. Hence the comparison
   is equivalent to existence of a prime in the class together with every
   such prime exceeding $T_d$. No theorem asserting primes in every
   reduced progression is needed for this equivalence.

## Strongest attack

The problem says “values of $a$” without spelling out coprimality.
Counting arbitrary integer translates would let a single class contribute
infinitely many values. The claim specifies residues below $d$, and both
congruence and the least prime depend only on the class. The scale
$\phi(d)$ agrees with counting reduced classes once.

Even counting *all* classes with a defined least prime gives the same
qualifying set eventually. If a nonunit class contains a prime $q$,
then $\gcd(q,d)=\gcd(a,d)>1$, so $q\mid d$. Write $d=q^e m$
with $e\ge1$ and $q\nmid m$. The $q$ numbers $1+jm$ for
$0\le j<q$ are distinct modulo $d$, all coprime to $m$, and exactly
one is divisible by $q$. Thus $\phi(d)\ge q-1$, giving
$q\le 2\phi(d)<T_d$ once $\log d>2$. Such a class fails even before
imposing coprimality. Assigning infinity to an empty class could produce
spurious successes, for example $4\bmod 6$, but infinity is no least
prime and the claim and Lean statement both exclude nonunits.

## Checklist

- **Quantifiers and scope.** Match. Every sufficiently large modulus is
  covered. Only the specified proportion of classes must qualify.
- **Circularity.** No target assumption or induction enters the translation.
- **Model and convention changes.** No relaxation or average. The class
  representatives, prime predicate and minimum give the stated objects.
- **Finite and statistical overreach.** Inapplicable. No samples or finite
  tests support the equivalence.
- **Uniformity.** Match. Both constants precede the tail quantifier.
- **Extremal conclusions.** Match. The minimum is attained for every
  counted class. No optimal constant is claimed.
- **Consequences and composition.** Both definitions feed the selected
  theorem without an additional premise. The argument above covers the
  full question. There is no further consequence in the excerpts.
- **Computation.** Inapplicable. There are no numerical routines, certified
  bounds or test harnesses in the fidelity argument.
- **Reproduction.** Inapplicable. No run, cached output or replay result is
  used as evidence.
- **Source and verdict fidelity.** The comparison matches both supplied
  excerpts. No prior reviewer ruling is used.

## Premises and verdict

The review assumes the ordinary Lean and Mathlib meanings of the imported
notation and operations. It consumes no local claim as a theorem, external
proof, or batch dependency. The excerpts provide the mathematical targets.

**Full affirmative statement.** I found no discrepancy between the selected
challenge type, the claim and the problem under the stated residue convention.
The `sorry` at line 30 is a comparison placeholder. This review establishes
no proof result, elaboration check, solution-to-challenge identity, axiom
audit or kernel replay. It assigns no grade or tier.
