---
name: diophantine_problems/openai_2026_abc_conjecture_lean/abc
title: "abc: the abc conjecture in OpenAI's Lean development"
desc: |
  The comparator statements abc, abc.variants.lt_constant_mul and
  abc.variants.quality of OpenAI's release, the finiteness, uniform-constant
  and quality forms of the abc conjecture, with the Formal Conjectures text.
  Claims checked only; nothing was built.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

Write $\operatorname{rad}(n)$ for the product of the distinct primes dividing
$n$ (`radical n := n.primeFactors.prod id`). The comparator file
`lean/ComparatorChallenges/ClassicalABC.lean` (lines 46--67) states, with each
proof left as `sorry`, three theorems in the namespace `OAI.NumberTheory.ABC`;
the solution module `lean/OAI/NumberTheory/ABC/Main.lean` (lines 46--107)
gives them with the release's proofs. In each, $(a,b,c)$ runs over triples of
positive integers with $a+b=c$ that are pairwise coprime, and $\varepsilon$ is
a positive real number.

- `abc.variants.lt_constant_mul`: for every $\varepsilon>0$ there is a real
  $K$ with $c<K\operatorname{rad}(abc)^{1+\varepsilon}$ for every such
  triple.
- `abc`: for every $\varepsilon>0$ only finitely many such triples have
  $\operatorname{rad}(abc)^{1+\varepsilon}<c$.
- `abc.variants.quality`: for every $\varepsilon>0$ only finitely many such
  triples have quality $\log c/\log\operatorname{rad}(abc)>1+\varepsilon$.

The coprimality hypothesis is written for the set $\{a,b,c\}$. When $a=b$ the
set is $\{a,c\}$ and the hypothesis asks only that $a$ and $c=2a$ be coprime,
which forces $a=b=1$; so it is the usual pairwise coprimality. The two main
signatures, as the solution module gives them (the comparator file has the
same text):

```lean
theorem abc.variants.lt_constant_mul (ε : ℝ) (hε : 0 < ε) : ∃ K,
    ∀ (a b c : ℕ), 0 < a → 0 < b → 0 < c → ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    c < K * (radical <| a * b * c : ℝ)^(1 + ε) := by
```

```lean
theorem abc (ε : ℝ) (hε : 0 < ε) :
    {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
    a + b = c ∧ (radical <| a * b * c : ℝ)^(1 + ε) < c}.Finite := by
```

These are the finiteness form (`abc`) and the uniform-constant form
(`lt_constant_mul`) of the conjecture of Masser and Oesterlé. Apart from the
namespace, the attributes and some docstring wording, the three statements and
the definitions of `radical` and `quality` have the same text as the theorems
`ABC.abc`, `ABC.abc.variants.lt_constant_mul` and `ABC.abc.variants.quality`
of `FormalConjectures/Wikipedia/ABC.lean` in google-deepmind/formal-conjectures
at commit `4489be7ac2d63a9b10b40960ded56f3191755336`. The Formal Conjectures
name `ABC.abc` therefore belongs to the finiteness form, not to the
uniform-constant form. The constant $K$ of `lt_constant_mul` is existential;
the explicit form is
[[diophantine_problems/openai_2026_abc_conjecture_lean/explicit_abc_bound|explicit_abc_bound]].

**Source.** OpenAI's mathematics release, <https://github.com/openai/math>,
commit `d8a83e95f2784780115951f4e26343f0de305676`: the comparator file and its
configuration `ClassicalABC.json` (solution module `OAI.NumberTheory.ABC.Main`,
permitted axioms `propext`, `Quot.sound`, `Classical.choice`), the solution
module named above, and the catalog `lean/formalization.yaml`, which lists the
three declarations under `status.main_results`. The manuscript is *The abc
conjecture* (December 11, 2026 edition). Provenance and attestations are on
[[diophantine_problems/openai_2026_abc_conjecture_lean/_index|the card]].

**Read status.** Claims checked: the three statements were read clause by
clause in the comparator file and in the solution module, and compared with the
Formal Conjectures file. The proofs were followed one level down, to the
declarations named in the proof pointer, and no further. Nothing was built,
replayed or run through Comparator here, and nothing here is independently
reviewed.

## Proof pointer

In the solution module, `lt_constant_mul` is one application:
`Rational.reduction finite_obstruction ε hε` yields a $K$ with
$c\le K\operatorname{rad}(abc)^{1+\varepsilon}$, and $K+1$ gives the strict
inequality. `finite_obstruction : FiniteObstruction`
(`ABC/FiniteObstruction.lean`) is `Assembly.reduction Cost.no_transport`; its
docstrings call it the finite obstruction of Section 2 of the manuscript,
obtained by combining the assembly of Sections 5--8 with the tensor price
argument of Sections 9--12. `Rational.reduction` (`ABC/Rational/Reduction.lean`)
is described as classical abc from the finite obstruction, through a result
for finite lists of triples (`forbidden`). `abc` follows from
`lt_constant_mul` at $\varepsilon/2$: an exception has
$\operatorname{rad}(abc)<K^{2/\varepsilon}$, which bounds $c$. `quality`
follows from `abc` by taking logarithms.

In the manuscript the corresponding route is the direct proof of the classical
conjecture: Theorem 2.1 (Finite obstruction, p. 9), Section 4 on finite lists
of triples, and the count of exceptional height ranges in Theorem D (p. 3),
whose proof is in Section 13. The manuscript presents this route as
independent of the effective truncated Vojta inequality, and read as text the
import closure of `ABC.Main` contains no module of `ABC/Effective`.

## Dependencies

Inside the release: the modules `OAI.NumberTheory.ABC.FiniteObstruction`,
`OAI.NumberTheory.ABC.Rational.Reduction` and
`OAI.NumberTheory.ABC.Rational.ProbesGrouping`, with their import closure of
507 modules (the card gives its make-up), on Mathlib at the revision the card
names. No input from outside the release and Mathlib is imported.

## Bears on

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: with
  Luca's abc-conditional theorem, `lt_constant_mul` would give
  $f(n)\to\infty$; unrefereed.
- [[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]]: with
  Luca's 2007 deduction, these statements would give finiteness; unrefereed.
- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: through
  Overholt's deduction, finitely many solutions and no bound; unrefereed.
