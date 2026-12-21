---
name: diophantine_problems/openai_2026_beals_conjecture_primes_order_three/beal
title: "beal: Beal's conjecture in OpenAI's manuscript and Lean development"
desc: |
  Theorem 1.1 of OpenAI's manuscript Beal's conjecture and primes of order
  three, the Lean theorem conjecture and the comparator statements
  beal_conjecture and fermatLastTheorem of the same release. Claims checked
  only; nothing was built.
created: 2026-12-19T00:39:02Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

Theorem 1.1 of the manuscript (p. 1; `build/main.tex`, lines 115--121): if
$x,y,z$ are positive integers and $x^i+y^j=z^k$ with integers $i,j,k\ge3$, then
some prime divides all three of $x$, $y$ and $z$.

The Lean development states it as `OAI.NumberTheory.Beal.conjecture`
(`lean/OAI/NumberTheory/Beal/Main.lean`, lines 31--35), in natural numbers
with positive bases, exponents at least $3$ and a common prime divisor of the
three bases. The comparator file `lean/ComparatorChallenges/Beal.lean` states,
with its proof left as `sorry`, `BealConjecture.beal_conjecture`
(lines 22--26): for nonzero natural numbers $A,B,C$ and exponents $x,y,z>2$
with $A^x+B^y=C^z$, the greatest common divisor of $A$, $B$, $C$ exceeds $1$.
Over the natural numbers these say the same thing: a nonzero natural number is
positive, an exponent above $2$ is at least $3$, and a greatest common divisor
above $1$ has a prime factor. The solution module
`OAI/NumberTheory/Beal/GCD.lean` derives the comparator form from
`conjecture`; its header says that the statement is adapted from the Formal
Conjectures file `FormalConjectures/Wikipedia/BealConjecture.lean` at commit
`9ffa7bd5a460631db90ce965bf3121f3d66d31fb`.

The second comparator file, `lean/ComparatorChallenges/FermatLastTheorem.lean`,
states with `sorry` the theorem `OAI.NumberTheory.Beal.fermatLastTheorem`,
whose type is Mathlib's `FermatLastTheorem`: for every $n\ge3$ there are no
nonzero natural numbers $a,b,c$ with $a^n+b^n=c^n$.
`OAI/NumberTheory/Beal/FermatLastTheorem.lean` derives it from Beal's
conjecture by reducing to coprime bases, as `lean/docs/385.md` says.

```lean
-- lean/ComparatorChallenges/Beal.lean
def bealConjecture : Prop := ∀ {A B C x y z : ℕ},
    A ≠ 0 → B ≠ 0 → C ≠ 0 → 2 < x → 2 < y → 2 < z →
    A^x + B^y = C^z → 1 < Finset.gcd {A, B, C} id

theorem beal_conjecture : bealConjecture := by
  sorry
```

```lean
-- lean/OAI/NumberTheory/Beal/Main.lean
theorem conjecture :
  ∀ a b c x y z : ℕ, 0 < a → 0 < b → 0 < c →
    3 ≤ x → 3 ≤ y → 3 ≤ z →
    a ^ x + b ^ y = c ^ z →
    ∃ p : ℕ, Nat.Prime p ∧ p ∣ a ∧ p ∣ b ∧ p ∣ c := by
```

```lean
-- lean/ComparatorChallenges/FermatLastTheorem.lean
theorem fermatLastTheorem : FermatLastTheorem := by
  sorry
```

**Source.** OpenAI's mathematics release, <https://github.com/openai/math>,
commit `d8a83e95f2784780115951f4e26343f0de305676`: the manuscript *Beal's
conjecture and primes of order three* (December 14, 2026 edition,
`build/main.tex`); the comparator files and their configurations `Beal.json`
(solution module `OAI.NumberTheory.Beal.GCD`) and `FermatLastTheorem.json`
(solution module `OAI.NumberTheory.Beal.FermatLastTheorem`), each permitting
the axioms `propext`, `Quot.sound` and `Classical.choice`; the solution modules
and `Main.lean`; and the catalog `lean/formalization.yaml`, which lists
`BealConjecture.beal_conjecture` and `OAI.NumberTheory.Beal.fermatLastTheorem`
under `status.main_results`. Provenance, attestations and the outside check of
A. V. Sutherland are on
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|the card]].

**Read status.** Claims checked: Theorem 1.1, the two comparator statements and
`conjecture` were read clause by clause, and the proof of Theorem 1.1 in
Section 2 of the manuscript and the top-level steps of the Lean proof were
read. Theorems 1.2 and 1.3, on which Section 2 rests, were read as statements
only, and the Lean proofs were not followed below the declarations named in
the proof pointer. Nothing was built, replayed or run through Comparator here,
and nothing here is independently reviewed.

## Proof pointer

**The manuscript.** Section 2 (pp. 4--8) assumes Theorems 1.2 and 1.3, whose
proofs in Sections 3 to 7 it calls independent of the argument there. A
counterexample gives a primitive sum. If at most one exponent is $3$, two terms
are $4$-full, Theorem 1.2 bounds the largest term by $2^{57}$, and Lemma 2.1, a
finite computation, excludes every primitive sum $x^i+y^j=z^k<2^{57}$ in
positive integers with exponents at least $3$, at most one of them equal to
$3$. Otherwise
the equation is $x^3+y^3=z^k$ with signed bases. For $k\ge4$ its three linear
factors over the Eisenstein integers, with a common factor removed, form a
primitive sum of $4$-full terms to which Theorem 1.3 applies. The manuscript
reduces $k$ to $4$ or an odd
prime and treats three cases: a classical descent for three cubes, Bruin's
computer-assisted results for $k=4$ and $k=5$, and, for primes $k\ge7$, a
$k$th root of a reduced factor whose trace gives a divisor of $x+y$ that the
height bound makes small enough to exclude by congruences. Section 2.5 puts
these together.

**The Lean development.** The proof of `conjecture` (`Main.lean`, lines
36--44) forms the height inequality `height`, the term
`global_of_spectral @Spectral.inequality localBridge` of type
`Global Shape.Local`
([[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|result page]]),
derives from it `rationalBounds`, `degreeSix_of_global` and
`degreeTwelve_of_global`, and applies `conjecture_of_signature_families`
(`Signatures.lean`, line 56). Its docstring says that the conjecture follows by
excluding four families of sorted reduced signatures: $i\ge4$ or $j\ge5$;
$(3,3,p)$ for primes $p\ge5$; $(3,4,5)$; and $(3,4,p)$ for primes $p\ge7$, with
$(3,3,3)$, $(3,3,4)$ and $(3,4,4)$ excluded in `SmallSignatures`. The four
families are discharged by `Pair.exclude`, `exclude33k height`,
`Edwards.exclude345` and `Mordell.exclude34` with `Klein.finite347`.
`lean/docs/385.md` says that this proof differs from the manuscript's. The
header of `Main.lean` says that Lean checks the finite computations, which the
original work did in Python, NumPy and SymPy; in the Beal folder they include
24 lines of `decide +kernel`.

**The outside check.** Sutherland's page, read on 18 December 2026, reports
that both comparator theorems depend on exactly `propext`, `Classical.choice`
and `Quot.sound`, that every module of the solutions passed Lean's kernel
checker and lean4lean, and that both challenges passed Comparator and the
external kernels it names. It also says that whether the challenge statements
say what the papers claim is a separate question that its checks do not
settle. These are Sutherland's statements, recorded as his; nothing was built
here.

## Dependencies

The manuscript: Theorems 1.2 and 1.3, which rest on Theorem 3.3 of the
companion manuscript *Absolute spectral height inequalities on the projective
line* and on statements of the companion *The Erdős–Mollin–Walsh conjecture
and gaps in powerful progressions*; Bruin's results for $x^3+y^3=z^4$ and
$x^3+y^3=z^5$; and the searches that the folder `verification/` reproduces.
The Lean development: the declarations above and their import closure of 924
modules for `GCD` and 925 for `FermatLastTheorem` (the card gives the
make-up), on Mathlib at the revision the card names, with no input from outside
the release and Mathlib.

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: the
  Brocard–Ramanujan claims of the same week use the height inequality of this
  proof, `Cyclic.Global`, not this theorem; the development is unrefereed.
- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]:
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|Hartley]]'s
  claims likewise use `Cyclic.Global`, not this theorem; the development is
  unrefereed.
