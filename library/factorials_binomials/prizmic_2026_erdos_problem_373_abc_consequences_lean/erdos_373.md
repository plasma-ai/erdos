---
name: factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_373
title: "erdos_373: n! = a_1!...a_k! has only finitely many solutions"
desc: |
  A Lean theorem with no hypothesis, in the Formal Conjectures form, that
  n! = a_1!...a_k! with n - 1 > a_1 >= ... >= a_k >= 2 has only finitely many
  solutions; proved by applying M. V. Prizmic's Lean proof that abc implies it
  to OpenAI's Lean abc theorem. Read as text and not built here.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

Only finitely many tuples $(n,a_1,\dots,a_k)$ of natural numbers with
$n-1>a_1\ge a_2\ge\cdots\ge a_k\ge2$ satisfy $n!=a_1!\,a_2!\cdots a_k!$.

The declaration is `Erdos373.erdos_373`, stated with `sorry` in
`Challenge.lean` and proved in `Solution.lean`; `Solution.lean` takes the set
`Erdos373.S` from `Erdos373Abc/Basic.lean`, where it is defined with the same
text as in `Challenge.lean`. Quoted from `Challenge.lean` without docstrings and
proof (MIT License; the set is copied from Formal Conjectures, Apache License
2.0):

```lean
abbrev S : Set (ℕ × List ℕ) :=
  {(n, l) | n ! = (l.map Nat.factorial).prod ∧ l.Pairwise (· ≥ ·)
    ∧ l.headI < (n - 1 : ℕ) ∧ ∀ a ∈ l, 1 < a }

theorem erdos_373 : S.Finite
```

A pair $(n,l)$ is in `S` when the factorials of the entries of the list $l$
multiply to $n!$, the entries are nonincreasing and all at least $2$, and the
first entry is less than $n-1$, with truncated subtraction and the first entry
of the empty list taken as $0$. The empty list would need $n!=1$, so $n\le1$
and $n-1=0$, and the condition on the first entry fails; so every element of
`S` is a solution with $k\ge1$, and every solution gives one. `S.Finite` is
therefore the statement of
[[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]]. Formal
Conjectures marks the theorem research open.

The record's archive states the same theorem as `Unconditional.erdos_373` in
`lean/openai_unconditional/MarkPort/Unconditional373.lean`:

```lean
theorem erdos_373 : Erdos373.S.Finite :=
  Erdos373Abc.finite_of_abc fun ε hε => OAI.NumberTheory.ABC.abc ε hε
```

**Source.** `Challenge.lean`, `Solution.lean` and `Erdos373Abc/` of the
repository markprizmic1-source/erdos373-lean at commit
`95789428061ba23a3fcda5509c0dbede0acbbc17`, dated 12 December 2026 (20:47
UTC), and the archive of Zenodo record 10.5281/zenodo.25135074; the
[[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|card]]
gives both and their pins.

**Read status.** Claims checked: the set and the statement were read clause by
clause at that commit and compared with the file
`FormalConjectures/ErdosProblems/373.lean` of Formal Conjectures as read on
2026-12-18, where they are the same text. The hypothesis of `finite_of_abc` was
compared with `OAI.NumberTheory.ABC.abc` at the openai/math merge
`0a7d702ba75db81ba09de7600adeefcd637588c1`. Nothing was built here and no step
of the proof was checked.

## Proof pointer

`Solution.lean` proves the theorem as
`Erdos373Abc.finite_of_abc fun ε hε => OAI.NumberTheory.ABC.abc ε hε`. The
theorem `finite_of_abc` of `Erdos373Abc/Main.lean` has the signature

```lean
theorem finite_of_abc (habc : AbcConjecture) : Erdos373.S.Finite
```

where `AbcConjecture` (`Erdos373Abc/Bridge.lean`) states, for every
$\varepsilon>0$, that only finitely many coprime triples $a+b=c$ of positive
integers have $c>\operatorname{rad}(abc)^{1+\varepsilon}$.

The steps, as the Palomar entry PALOMAR-2026-12-10-000029 describes them and
the files carry them out:

- `Bridge.lean` turns the finite exceptional sets into a constant
  (`exists_const`): with $\varepsilon=1/2$ there is a natural number $K>0$
  with $c\le K\operatorname{rad}(abc)^{3/2}$ for all positive coprime
  $a+b=c$.
- With $a=a_1$, $A=a_2$ and $m=n-a$, the product $(a+1)\cdots n$ equals
  $a_2!\cdots a_k!$. So every prime factor of it is at most $A$, the interval
  $(a,n]$ contains no prime, $A!$ divides the product, and Bertrand's postulate
  gives $n<2a$ (`Basic.lean`).
- Abc on $(n-1)+1=n$ gives $\log n\le\log K+\tfrac32A\log4$.
- If $m\le n^{1/20}$, the product of the radicals of $a+1,\dots,n$ is at most
  $m!$ times the product of the primes up to $A$; by pigeonhole two of them,
  $x<y$, have small radicals, and abc on $x+(y-x)=y$ fails once $n$ is large.
- If $m>n^{1/20}$, $A!\le n^m$ gives $A\le20m$, and
  $\binom nm\le n^{\pi(A)}$ with the prime number theorem gives
  $a+1<e^{800}m$. Mathlib's theorem on primes in short intervals then puts a
  prime in $(a,n]$ once $n$ is large, a contradiction (`Analysis.lean`,
  `eventually_not_sol`).
- So every solution has $n<N$ for some $N$; its entries are below $N$ and its
  length is at most $N!$, since each factor $a_i!$ is at least $2$, and there
  are finitely many such lists (`Main.lean`).

From OpenAI's development the proof uses one theorem,
`OAI.NumberTheory.ABC.abc` in `OAI/NumberTheory/ABC/Main.lean`, whose statement
is that of Formal Conjectures' `ABC.abc`; the repository's copy of that file is
identical with OpenAI's at the merge above. `AbcConjecture` uses the
repository's own `ABC.radical`, with the same body as OpenAI's `radical`, so
the application relies on Lean unfolding the two definitions. The prime
number theorem enters as Mathlib's `Nat.isEquivalent_primeCounting`, the
short-interval theorem as `Nat.eventually_exists_prime_mem_Ioc_sub`.

## Dependencies

- `OAI.NumberTheory.ABC.abc` of OpenAI's Lean development
  ([[diophantine_problems/openai_2026_abc_conjecture_lean/abc|result page]]),
  unrefereed, and with it the 507 modules of `OAI/` in the import closure, 34
  of them among the 36 files of the folder that `PORTING.patch` changes to
  build on Lean v4.36.0.
- `Erdos373Abc.finite_of_abc`, Prizmic's conditional proof, registered as
  PALOMAR-2026-12-10-000029 and recorded by Formal Conjectures as
  `erdos_373.variants.of_abc`; it has no card here.
- Mathlib at `v4.36.0`, for Bertrand's postulate, the prime number theorem and
  the theorem on primes in short intervals.
- The work credits the implication from abc to F. Luca (2007)
  ([[../wiki/problems/factorials_binomials/E0373/claims/2007_11_01_luca|claim page]]);
  the Lean proof does not assume Luca's theorem.

## Bears on

- [[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]]: the
  problem's finiteness statement with no hypothesis, resting on OpenAI's
  unrefereed Lean proof of abc. It gives no bound on the solutions, so nothing
  on Hickerson's conjecture about the largest one.
