---
name: factorials_binomials/guillabert_2026_crx_erdos_373/erdos_373
title: "erdos_373: n! = a_1!...a_k! has only finitely many solutions"
desc: |
  Guillabert proves in Lean that $n!=a_1!\cdots a_k!$ with
  $n-1>a_1\ge\cdots\ge a_k\ge2$ has only finitely many solutions across
  all lengths $k$.
created: 2026-12-19T00:25:48Z
updated: 2026-12-22T02:47:05Z
---

***

## Statement

Only finitely many tuples $(n,a_1,\dots,a_k)$ of natural numbers with
$n-1>a_1\ge a_2\ge\cdots\ge a_k\ge2$ satisfy $n!=a_1!\,a_2!\cdots a_k!$.

The declaration is `Erdos373.erdos_373`, stated with `sorry` in
`Challenge.lean` and proved in `Solution.lean`, each of which defines the set
`Erdos373.S` with the same text. Quoted from `Challenge.lean` without
docstrings and proof (copied there from Formal Conjectures, Apache License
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
of the empty list taken as $0$. The empty list would need $n\le1$, where the
condition on the first entry fails; so the elements of `S` are exactly the
solutions, and `S.Finite` is the statement of
[[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]]. The
list length records $k$ and its product retains repeated factors.

**Source.** `Challenge.lean`, `Solution.lean` and `Derivations.lean` of the
[[factorials_binomials/guillabert_2026_crx_erdos_373/_index|registered revision]]
of `max-otc/crx-erdos-373`, dated 12 December 2026. The card compares the
two branches and identifies the port of OpenAI's abc proof.

**Read status.** Proof verified for `Erdos373.erdos_373`. The
[[factorials_binomials/guillabert_2026_crx_erdos_373/evidence/verify/replay_receipt|kernel replay]]
and
[[factorials_binomials/guillabert_2026_crx_erdos_373/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish the full finiteness statement.
The set and theorem were also compared with the file
`FormalConjectures/ErdosProblems/373.lean` of Formal Conjectures as read on
2026-12-18, where they are the same text. The hypothesis of
`erdos_373_of_abc` was compared with
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` at the openai/math merge
`0a7d702ba75db81ba09de7600adeefcd637588c1`.

## Proof pointer

`Solution.lean` proves the theorem as

```lean
theorem erdos_373 : S.Finite :=
  AbcCond.Erdos373.erdos_373_of_abc OAI.NumberTheory.ABC.abc.variants.lt_constant_mul
```

The theorem used and its hypothesis in `Derivations.lean`, quoted (Apache
License 2.0; `radical` is the file's own `AbcCond.radical`, and `FC_erdos_373`
is defined as `S.Finite` for the file's own copy `AbcCond.Erdos373.S` of the
set):

```lean
def MasserOesterle : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ,
    ∀ (a b c : ℕ), 0 < a → 0 < b → 0 < c → ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    c < K * (radical <| a * b * c : ℝ) ^ (1 + ε)

theorem erdos_373_of_abc (h : MasserOesterle) : FC_erdos_373
```

The route, from the file's docstring, with $a=a_1$, $b=a_2$, $n=a+d$ where
$d\ge2$, and $Q=a_2!\cdots a_k!=(a+1)\cdots(a+d)$:

- Every prime factor of $Q$ is at most $b$, and Bertrand's postulate gives
  $n\le2a+1$.
- The exponent of $2$ in $Q$ is at most $d+\log_2a+1$, while
  $\log m!\le v_2(m!)(\log b-\tfrac12)$ for $2\le m\le b$ once
  $b\ge4096^{4097}$; with $Q\ge(a+1)^d$ this gives $d\le4(\log a)^2$.
- Apply abc to $(x,1,x+1)$ for each $a<x<n$ and multiply the $d-1$
  inequalities. Since $\prod_{i=1}^d\operatorname{rad}(a+i)$ divides the
  product of the primes up to $b$ times $d!$, this gives
  $(d-1)\log a\le(d-1)\log K+4(b\log4+\log d!)$.
- Since $b!$ divides $Q\le n^d$, the last three steps bound $\log a$
  (`final_bound`); if instead $b<4096^{4097}$, abc on $(n-1)+1=n$ bounds $n$.
- So $n\le N$ for every solution (`bound_of_abc`); its entries are then at
  most $N$ and its length at most $N!$, and there are finitely many such lists
  (`finite_of_bound`).

From OpenAI's development the proof uses one theorem,
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` in
`OAI/NumberTheory/ABC/Main.lean`, the constant form of abc stated beside
`abc`. The application relies on Lean identifying `AbcCond.radical` with
OpenAI's `radical`, and `AbcCond.Erdos373.S` with `Erdos373.S`, by unfolding
definitions with the same bodies. On the default branch the import closure
of `Solution.lean` reaches two OpenAI modules that the tree does not hold, so
that tree cannot be built as published; the trees of the second branch hold
them.

## Dependencies

- `OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` of OpenAI's Lean
  development, beside the theorem of the result page
  [[diophantine_problems/openai_2026_abc_conjecture_lean/abc|abc]],
  with the 507 OpenAI modules in its import closure. The registered tree
  adapts four of them to Mathlib changes. The kernel replay covers the
  dependencies of the finiteness proof in that tree.
- Mathlib, at the revision in the registered tree's `lake-manifest.json`,
  for Bertrand's postulate and the factorial bounds.
- Helpers adapted from the repository synsis/CanonLeanBridge, as the file
  says.
- The README credits the implication to F. Luca (2007)
  ([[../wiki/problems/factorials_binomials/E0373/claims/2007_11_01_luca|claim page]])
  and the averaging over consecutive pairs to Luca, Saradha and Shorey; the
  Lean proof assumes neither.

## Bears on

- [[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]].
  The theorem proves finiteness with no hypothesis. It gives neither
  an explicit bound on $n$ nor a list of the solutions.
