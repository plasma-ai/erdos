---
name: factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398/erdos_398
title: "Erdos398.erdos_398: n! + 1 is a square only for n = 4, 5 and 7"
desc: |
  States in Lean, with no hypothesis, that the natural numbers n with n! + 1 a
  square are exactly 4, 5 and 7, the formal-conjectures statement of Problem
  398 word for word; derived from a height inequality of OpenAI's Lean
  development for Beal's conjecture and a kernel-checked certificate for
  8 <= n < 10^6.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

**`Erdos398.erdos_398`** (`lean/Erdos398Statement.lean`). The set of natural
numbers $n$ for which $n!+1=m^2$ for some natural number $m$ is $\{4,5,7\}$.
The theorem has no hypothesis. Quoted from the file, without its proof, in the
namespace `Erdos398` with `open Nat`:

```lean
theorem erdos_398 : {n | ∃ m, n ! + 1 = m ^ 2} = {4, 5, 7}
```

It is derived from the theorem `erdos_398` of `lean/Erdos398Pure.lean`, in the
root namespace, which states the same classification for each $n$:

```lean
theorem erdos_398 (n : ℕ) :
    (∃ m : ℕ, n.factorial + 1 = m^2) ↔ n = 4 ∨ n = 5 ∨ n = 7
```

[[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]] asks
whether $n!=x^2-1$ has solutions only for $n=4,5,7$. Over the natural numbers
$n!=x^2-1$ is $n!+1=x^2$, and $n=0,1,2,3$ give $n!+1=2,2,3,7$, none a square,
so the theorem is the problem's statement with the answer yes. Its type is
word for word the statement `erdos_398` of formal-conjectures'
`FormalConjectures/ErdosProblems/398.lean` at commit
`24fc04406e4499e8d972cea132361e7fa540a082`, where it is proved by `sorry` and
filed as an open research problem.

**Source.** F. Tariolle, *A Lean Proof of the Brocard–Ramanujan Conjecture
(Erdős #398)*, Lean 4 development,
<https://github.com/Tariolle/brocard-ramanujan>, at the commit the
[[factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398/_index|card]]
names; `lean/Erdos398Statement.lean` and `lean/Erdos398Pure.lean`. The same
theorem, at Lean `v4.36.0`, is the one the Palomar entry
PALOMAR-2026-12-18-000178 records for the package commit the card names.

**Read status.** Claims checked: both statements were read in the Lean source
at the card's commit, and the first was compared with the formal-conjectures
file at the commit above. Nothing was built here and no axiom report was
produced here; the repository's own report, `lean/axioms.txt`, lists
`propext`, `Classical.choice` and `Quot.sound` for both. No step of the proof
was checked. The card records the outside checks the source reports.

## Proof pointer

*The large case.* If $n!+1=m^2$ with $n\ge8$, then $m$ is odd, and
$X=(m-1)/2$ and $Y=(m+1)/2$ are consecutive integers with $XY=n!/4$. For
$n\ge15$, `pair_bound` (`lean/PrimeBook.lean`) applies the cyclic spectral
estimate to the pair $(X,Y)$ and to $(-Y,-X)$ and adds the two, with combined
coefficient $0.309+0.155=0.464$ by the README's account; the theorems of
`lean/LargeReduce.lean` and `brocard_endpoint` (`lean/BrocardEndpoint.lean`,
for $n\ge10^6$, from elementary bounds for the primorial, the central binomial
coefficient and $\log n!$) turn this into `brocard_bound`: $n!+1=m^2$ implies
$n<10^6$. The estimate enters as the hypothesis `Global Shape.Local` of
`brocard_bound_of_global` (`lean/Conditional.lean`), which `brocard_global`
(`lean/BrocardBound.lean`) supplies from OpenAI's development as
`global_of_spectral @Spectral.inequality localBridge`. The files
`lean/LowJets.lean` and `lean/HeightBridge.lean` adapt the degree-six
estimate of OpenAI's `Cyclic/DegreeSixBound.lean`, whose private
declarations they reach through `import all`.

*The finite case.* For $8\le n<10^6$, a certificate gives each $n$ one of 32
primes $p\equiv3\pmod4$ and a residue $a\not\equiv0\pmod p$ with
$n!+1+a^2\equiv0\pmod p$; since $-1$ is not a square modulo $p$, $n!+1$ is not
a square modulo $p$. The soundness of the format is proved in
`lean/KernelSound.lean`, the primes are checked by `decide +kernel`, the
$n<8$ are settled in `lean/KernelSmall.lean`, and
`lean/BrocardKernel/Certificate.lean` joins 41 data modules, which a script
generates and the tree at the card's commit does not hold. The theorem
`brocard_iff_of_small` combines the two cases.

## Dependencies

From [openai/math](https://github.com/openai/math) at commit
`d8a83e95f2784780115951f4e26343f0de305676`, under
`lean/OAI/NumberTheory/Beal/`: `Spectral.inequality`
(`SpectralBound/Inequality.lean`), `Cyclic.global_of_spectral`
(`Cyclic/Bridge.lean`), `localBridge` (`Cyclic/LocalEstimate.lean`), the
definitions `Global`, `LocalBridge` and `SpectralInequality`, and private
declarations of `Cyclic/DegreeSixBound.lean`. These are OpenAI's unrefereed
Lean development for Beal's conjecture, recorded on
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|its card]]
([[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|the height inequality]]).
Mathlib at OpenAI's pinned revision, as the card says, and Lean `v4.34.1`,
whose kernel evaluates the `decide +kernel` checks with its built-in
arithmetic on natural numbers. The 41 certificate data modules that
`lean/make_certificate.py` generates.

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: the
  theorem is the problem's statement with the answer yes, in Lean with no
  hypothesis. Its large case rests on OpenAI's unrefereed inequality, and the
  development is unrefereed.
