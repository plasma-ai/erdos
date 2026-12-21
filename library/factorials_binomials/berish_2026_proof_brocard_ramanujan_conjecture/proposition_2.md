---
name: factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/proposition_2
title: "Proposition 2: a signed height bound G(X) <= (1/3) log |X| + 5"
desc: |
  States that a weighted sum G(X) over the primes of X and X - 1, which
  rewards high powers in X - 1 and charges primes of low power in X, is at
  most (1/3) log |X| + 5 for every integer X with log |X| at least 27;
  derived on paper from the cyclic height inequality of OpenAI's Lean
  development for Beal's conjecture.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

For nonnegative integers $x,t$ the note puts $g(x,t)=\min(0,x/6-1)$ when
$x>0$, and, when $x=0$, $g(0,t)=0$ for $t<3$, $0.40t$ for $3\le t<5$,
$0.44t$ for $5\le t<12$ and $0.46t$ for $t\ge12$. For an integer
$X\notin\{0,1\}$ it puts

$$
G(X)=\sum_p g\bigl(v_p(X),v_p(X-1)\bigr)\log p,
$$

a finite sum over the primes dividing $X(X-1)$, with $v_p(p)=1$.

**Proposition 2** (version 2, p. 2). For every integer $X$ with
$\log|X|\ge27$, $G(X)\le\tfrac13\log|X|+5$.

The proof (p. 4) gives the constant $4.002$ in place of $5$. The bound is
not symmetric in $X$ and $X-1$: a prime of $X-1$ to a power at least $3$
counts positively, a prime of $X$ to a power below $6$ counts negatively.
The note applies it to $X=U$ and $X=-V$, where $U=V+1$, so that the two
roles are exchanged. Version 1 has no counterpart; its input is a different,
assumed inequality.

Hartley's paper states the same bound, for $X\notin\{0,1\}$ with
$\log|X|\ge27$, as its Proposition 2.1 and cites it as Berish's
Proposition 2; the page on
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a|Hartley's Theorem A]]
records how that paper uses it.

*In Lean.* Berish's development states a form restricted to divisors of a
factorial. The theorem `Brocard.FiberCalc.signed_of_global` in
`Brocard/FiberGlobal.lean` derives `SignedBound` from OpenAI's
`Global Shape.Local`; `SignedBound` is defined in `Brocard/Sharp.lean`, where
`award x t` is the function $g(x,t)$ above and `total n U V` sums
`award (U.factorization p) (V.factorization p) * log p` over the primes
$p\le n$. Quoted from the development (Apache License 2.0):

```lean
def SignedBound : Prop :=
  ∀ {n U V : ℕ} (X : ℤ), X.natAbs = U → (X - 1).natAbs = V →
    1 < U → 0 < V → U ∣ n.factorial → V ∣ n.factorial →
    27 ≤ log U → total n U V ≤ 1/3 * log U + 5

theorem signed_of_global (global : Global Shape.Local) : SignedBound
```

When $|X|$ and $|X-1|$ divide $n!$, every prime of $X(X-1)$ is at most $n$,
so the restricted sum is $G(X)$; and every $X$ with $\log|X|\ge27$ has some
such $n$. So `SignedBound` says the same as Proposition 2, as the note says
(p. 8).

**Source.** A. Berish, *A Proof of the Brocard–Ramanujan Conjecture*,
version 2, preprint dated 15 December 2026, 8 pp.; definitions and
Proposition 2, p. 2; proof, Section 2, pp. 2--4. The
[[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/_index|card]]
names the edition read. The Lean declarations are in the archive of
Berish's Lean record, version 1.0.0
([[factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/_index|Lean card]]).

**Read status.** Claims checked: the statement was read clause by clause on
the print and the TeX source, and compared with `award`, `total` and
`SignedBound` in the Lean archive. The proof was read for its structure and
its constants; it was not checked against the OpenAI declarations it
specializes, and nothing was built.

## Proof pointer

*The comparison* (Section 2.1, p. 2). The note specializes `Cyclic.Global`
of OpenAI's development, which `Cyclic.global_of_spectral` derives from
`Spectral.inequality` and `Cyclic.localBridge`. It takes the hexagonal case
of degree $3$ with $q=31/8$, a square root $z$ of $X$ and the rows
$(z,1),(-z,1)$. Their ratios $z,-z$ lie in the set
$R=\{z,-z,z^{-1},-z^{-1}\}$, which is closed under inversion and under every
automorphism over $\mathbb Q$. At finite places the minimal valuations are
$0$; at complex places the bound is $A=\tfrac13\log|X|+1$. Let $(h_p)$ have
finite support. If at every $p$ and every embedding into
$\overline{\mathbb Q}_p$ the two images $r,-r$ of $z,-z$ admit local gains
with mean at least $h_p$, then
$\sum_ph_p\log p\le A+\tfrac12\log3+\max\{0,\log(3|R|/2)+B(q)\}$ with an
explicit $B(q)$.

*The local tests* (Section 2.2, pp. 3--4). With $x=v_p(X)$, $t=v_p(X-1)$
and $\ell_p=\mathbf 1_{p=2}+\tfrac12\mathbf 1_{p=3}$, the note shows that
$h_p=g(x,t)-\ell_p$ is admissible. For $t<3$ it uses the inactive test of
`Shape.Local` and a bound on approximate derivations ("jets") of integers,
`JBound.intCast` and `JExact.intCast`. For $t\ge3$, where $x=0$, it uses the
paired test `Fiber.Input.gain` on the six-sheeted cover with the criterion
`Fiber.Valid`, taking $(M,j)=(3,0.40026)$, $(5,0.44)$ or $(12,0.46)$
according as $t<5$, $t<12$ or $t\ge12$; the value $J(3)\ge0.40026$ is
`Fiber.valid_six`, and the other two follow from it.

*The constant* (p. 4). Restoring $\sum_p\ell_p\log p$ and using
$3|R|/2\le6$ leaves a constant at most $3.002$ beyond $A$, by
`Fiber.expense_six`, so $G(X)\le\tfrac13\log|X|+4.002$.

## Dependencies

The height inequality of OpenAI's Lean development for Beal's conjecture
([[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|cyclic_global]]),
at commit `d8a83e95f2784780115951f4e26343f0de305676` of
[openai/math](https://github.com/openai/math): `Cyclic.Global`,
`Cyclic.global_of_spectral`, `Spectral.inequality`, `Cyclic.localBridge`,
`Shape.Local`, `Fiber.Input.gain`, `Fiber.Valid`, `Fiber.valid_six`,
`Fiber.expense_six`, `JBound.intCast` and `JExact.intCast`, all under
`OAI.NumberTheory.Beal`. That development is unrefereed.

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: the
  input from which the note's
  [[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/theorem_1|Theorem 1]]
  is deduced, applied to $X=U$ and $X=-V$ for $n!+1=m^2$.
