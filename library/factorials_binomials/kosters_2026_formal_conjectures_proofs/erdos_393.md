---
name: factorials_binomials/kosters_2026_formal_conjectures_proofs/erdos_393
title: "Erdos393.erdos_393: f(n) tends to infinity under an explicit abc bound"
desc: |
  States in Lean that the least spread f(n) of Problem 393 tends to infinity,
  under a hypothesis that copies the statement of the explicit abc bound in
  OpenAI's Lean development; f is the formal-conjectures definition, and the
  argument bounds the largest factor by the abc bound with delta = 1.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

**`Erdos393.erdos_393`** (`FormalConjecturesProofs/Erdos393.lean`). Assume
that for every real $\delta>0$ and all positive coprime integers $a,b$ with
$a+b=c$,
$$
c\le\mathrm{cutoff}(\delta)\,\mathrm{rad}(abc)^{1+\delta},
$$
where $\mathrm{cutoff}(\delta)=3^{H}$ with $H=2^{D^3}$, $D=2^{W^{50}}$,
$W=2^{\lceil64000/\eta\rceil}$ and $\eta=\delta/(1+2\delta)$. Then
$f(n)\to\infty$ as $n\to\infty$, where for $n\ge2$, $f(n)$ is the least
$m\ge1$ such that $n!$ is the product of a set of distinct natural numbers
whose least element is some $a$ and whose greatest is $a+m$, and $f(n)=0$ for
$n\le1$.

Quoted from the repository without proofs: the theorem, with `open Filter`;
the definition of $f$, which the file copies from formal-conjectures (Apache
License 2.0); and the hypothesis, from `EffectiveRoth/ABCInterface.lean`,
where `cutoff` and `radical` are defined as above.

```lean
theorem erdos_393 (hABC : EffectiveRoth.OAI.ExplicitABCBound) : Tendsto f atTop atTop

noncomputable def f (n : ℕ) : ℕ :=
  sInf {m : ℕ | 1 ≤ m ∧ ∃ a : ℕ, ∃ s ⊆ Finset.Icc a (a + m), a ∈ s ∧ a + m ∈ s ∧
    ∏ i ∈ s, i = n !}

def ExplicitABCBound : Prop :=
  ∀ (δ : ℝ), 0 < δ → ∀ (a b c : ℕ),
    0 < a → 0 < b → a + b = c → Nat.Coprime a b →
    (c : ℝ) ≤ (cutoff δ : ℝ) * (radical (a * b * c) : ℝ) ^ (1 + δ)
```

For $n\ge2$, `f n` is the $f(n)$ of
[[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: since
$m\ge1$ the set has at least two elements, and none is $0$, since the product
is $n!$. The problem asks for the behavior of $f(n)$; the conclusion
$f(n)\to\infty$ is the part of that question that formal-conjectures states as
its `erdos_393`, there with no hypothesis and proved by `sorry`. The
hypothesis is the statement of OpenAI's
`OAI.NumberTheory.ABC.Effective.explicit_abc_bound`, as compared on the
[[factorials_binomials/kosters_2026_formal_conjectures_proofs/_index|card]];
the theorem itself uses it only at $\delta=1$.

**Source.** M. Kosters, `FormalConjecturesProofs`, in the Lean 4 repository
<https://github.com/michielkosters/lean>, at the commit the
[[factorials_binomials/kosters_2026_formal_conjectures_proofs/_index|card]]
names; `FormalConjecturesProofs/Erdos393.lean`, with
`EffectiveRoth/ABCInterface.lean`.

**Read status.** Claims checked: the theorem, the definition of $f$ and the
hypothesis were read in the Lean source at the card's commit, the definition
compared with formal-conjectures' file and the hypothesis with OpenAI's
challenge file, as the card says. The proof was read for its structure; no
step was checked, and nothing was built here.

## Proof pointer

Restated from the Lean proof. Suppose $f(n)\le M$ for some $n\ge2$, and take a
set of factors of $n!$ with least element $a$ and greatest $a+m$, where
$1\le m\le M$; both $a$ and $a+m$ divide $n!$. With $g=\gcd(a,m)$, the
numbers $a/g$, $m/g$ and $(a+m)/g$ form a coprime sum whose radical is at
most $m$ times the product of the primes up to $n$, so at most $M\cdot4^n$.
The hypothesis at
$\delta=1$ gives $(a+m)/g\le\mathrm{cutoff}(1)(M\cdot4^n)^2$, so
$a+m\le K_0\,16^n$ with $K_0=M^3\,\mathrm{cutoff}(1)$. The set has at most
$M+1$ elements, none above $a+m$, so $n!\le(K_0\,16^n)^{M+1}$, which fails
for all large $n$. Nothing of OpenAI's development is imported: the
hypothesis is a copy of its statement.

## Dependencies

The hypothesis `ExplicitABCBound`, the statement that OpenAI's development
proves as `explicit_abc_bound` in
`lean/OAI/NumberTheory/ABC/Effective/Main.lean`
([[diophantine_problems/openai_2026_abc_conjecture_lean/explicit_abc_bound|its result page]]),
unrefereed. Private lemmas of the same file, for the existence of a
factorization when $n\ge2$ and for the eventual inequality of the last step;
the lemma `radical_le_of_prime_dvd` of `EffectiveRoth/ABCInterface.lean`;
`FormalConjecturesProofs/Erdos936.lean`, which the file imports; and Mathlib
at `v4.36.0`, with its bound $\prod_{p\le n}p\le4^n$
(`primorial_le_four_pow`).

## Bears on

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: the
  theorem gives $f(n)\to\infty$, the formal-conjectures reading of the
  question, under the explicit abc bound; it says nothing on the rate. The
  repository's unconditional form is on
  [[factorials_binomials/kosters_2026_formal_conjectures_proofs/verified_erdos_393|its own page]].
