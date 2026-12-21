---
name: factorials_binomials/prizmic_2026_erdos_problem_393_unconditionally_lean_4/erdos_393
title: "erdos_393: the least spread f(n) of Problem 393 tends to infinity"
desc: |
  A Lean theorem with no hypothesis, in the Formal Conjectures form, that the
  least spread f(n) of Problem 393 tends to infinity, with the corollary that
  n! = x(x+1) for only finitely many n; proved by applying D. Veljjanoski's Lean
  proof of Luca's abc implication to OpenAI's Lean abc theorem. Not built here.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

For $n\ge2$ let $f(n)$ be the least $m\ge1$ such that $n!=a_1\cdots a_t$ with
integers $a_1<\cdots<a_t=a_1+m$. Then $f(n)\to\infty$: for every $M$ there is
an $N$ such that $f(n)\ge M$ for every $n\ge N$. As a consequence, $f(n)=1$,
that is $n!=x(x+1)$ for some integer $x$, holds for only finitely many $n$.

The declarations are `Erdos393.erdos_393` and
`Erdos393.erdos_393.variants.infinitely_often_one`, stated with `sorry` in
`Challenge.lean` and proved in `Solution.lean`, with the definition
`Erdos393.f`. Quoted from `Challenge.lean` without docstrings and proofs (MIT
License; the definition is copied from Formal Conjectures, Apache License 2.0):

```lean
noncomputable def f (n : ℕ) : ℕ :=
  sInf {m : ℕ | 1 ≤ m ∧ ∃ a : ℕ, ∃ s ⊆ Finset.Icc a (a + m), a ∈ s ∧ a + m ∈ s ∧
    ∏ i ∈ s, i = n !}

theorem erdos_393 : Tendsto f atTop atTop

theorem erdos_393.variants.infinitely_often_one :
    ¬ {n : ℕ | f n = 1}.Infinite
```

In the Lean definition the factors form a finite set $s$ of natural numbers
inside $[a,a+m]$ that contains both ends and has product $n!$. For $n\ge2$ such
a set exists (for instance $\{1,n!\}$), its elements are positive and distinct,
and the least $m$ is the $f(n)$ of
[[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]. For
$n\le1$ no such set exists and `f n` is $0$, which does not affect a limit.
`Tendsto f atTop atTop` says that $f(n)\to\infty$. The problem asks for the
behavior of $f(n)$; Formal Conjectures takes $f(n)\to\infty$ as the statement
of `erdos_393`, and the theorem answers that question, not the question of how
fast $f(n)$ grows. The variant in Formal Conjectures asks whether
$\{n: f(n)=1\}$ is infinite; the repository states its negation.

**Source.** `Challenge.lean` and `Solution.lean` of the repository
markprizmic1-source/erdos393-lean at commit
`e78c82a592812d0846bcea18b4701cffccd52a4c`, dated 12 December 2026 (21:53
UTC); the
[[factorials_binomials/prizmic_2026_erdos_problem_393_unconditionally_lean_4/_index|card]]
gives the repository and its pins.

**Read status.** Claims checked: the definition and both statements were read
clause by clause at that commit and compared with the file
`FormalConjectures/ErdosProblems/393.lean` of Formal Conjectures as read on
2026-12-18, where the definition and `erdos_393` are the same text. The
hypothesis of `erdos_393.variants.luca` was compared with
`OAI.NumberTheory.ABC.abc` at the openai/math merge
`0a7d702ba75db81ba09de7600adeefcd637588c1`. Nothing was built here and no step
of the proof was checked.

## Proof pointer

`Solution.lean` proves `erdos_393` as
`erdos_393.variants.luca fun ε hε => OAI.NumberTheory.ABC.abc ε hε`, applying
D. Veljjanoski's earlier conditional theorem, registered in the Palomar
registry on 2 November 2026, to OpenAI's theorem. The variant then follows:
$f(n)\ge2$ for all $n$ from some $N$ on, so the $n$ with $f(n)=1$ lie below $N$.

`erdos_393.variants.luca`, D. Veljjanoski's proof in `Erdos393Luca.lean`,
follows its docstring. If $f$ does not tend to infinity, some value $m$ recurs
for infinitely many $n$, and since a factorization of spread $m$ has a shape
$T\subseteq\{0,\dots,m\}$ with $0\in T$, one shape $T$ with $d=|T|\ge2$
occurs infinitely often: $\prod_{i\in T}(a+i)=n!$ for infinitely many pairs
$(a,n)$. With $y=da+\sum_{i\in T}i$ the product becomes
$d^d\,n!=y^d+y^kR(y)$, where $R$ is an integer polynomial with $R(0)\ne0$ and
$k+\deg R\le d-2$ (for example, $T=\{0,1\}$ gives $R=-1$). Put $j=d-k$ and
$N=y^j+R(y)$, so that $d^d\,n!=y^kN$ and $N=d^d\,n!/y^k$ is a positive divisor
of $d^d\,n!$. If $R(y)=0$, then $y$ divides $R(0)$ and is bounded. Otherwise
the common factor of $y^j$ and $|R(y)|$ divides $R(0)^j$, a constant; after
it is removed, the abc statement with $\varepsilon=1/(2d)$ is applied to
$y^j+R(y)=N$ when $R(y)>0$ and to $N+|R(y)|=y^j$ when $R(y)<0$. Together with
$\operatorname{rad}(n!)\le4^n$ this bounds $y$ by an exponential in $n$, while
$y^d\ge n!$ grows faster. This is Luca's argument for $P(x)=n!$, written for
these polynomials without assuming Luca's theorem.

From OpenAI's development the proof uses one theorem, `OAI.NumberTheory.ABC.abc`
in `OAI/NumberTheory/ABC/Main.lean`, whose statement is that of Formal
Conjectures' `ABC.abc`. The repository's copy of that file is identical with
OpenAI's at the merge above. The hypothesis of `luca` uses
`Erdos393Luca.lean`'s own `ABC.radical`, with the same body as OpenAI's
`radical`, so the application relies on Lean unfolding the two definitions.

## Dependencies

- `OAI.NumberTheory.ABC.abc` of OpenAI's Lean development
  ([[diophantine_problems/openai_2026_abc_conjecture_lean/abc|result page]]),
  unrefereed, and with it the 507 modules of `OAI/` in the import closure, 34
  of them among the 36 files of the folder that `PORTING.patch` changes to
  build on Lean v4.36.0.
- `Erdos393.erdos_393.variants.luca`, Veljjanoski's Lean proof, registered as
  PALOMAR-2026-11-02-000011 and cited by Formal Conjectures; it has no card
  here.
- The argument of
  [[factorials_binomials/luca_2002_diophantine_equation_result_m/proposition_1|Proposition 1 of Luca's paper of 2002]],
  which the Lean proof follows and does not assume.
- Mathlib at `v4.36.0`.

## Bears on

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]:
  $f(n)\to\infty$ with no hypothesis, resting on OpenAI's unrefereed Lean proof
  of abc. It removes the hypothesis from Luca's conditional result
  ([[../wiki/problems/factorials_binomials/E0393/claims/2002_01_01_luca|claim page]])
  and says nothing on how fast $f(n)$ grows.
