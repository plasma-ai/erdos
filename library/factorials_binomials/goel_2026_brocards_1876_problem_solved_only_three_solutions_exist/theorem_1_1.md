---
name: factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/theorem_1_1
title: "Theorem 1.1: n! + 1 = m^2 only for n = 4, 5 and 7"
desc: |
  States that the only positive integer solutions of n! + 1 = m^2 are (4, 5),
  (5, 11) and (7, 71), deduced from a theorem of OpenAI's unrefereed
  manuscript on the Erdos-Mollin-Walsh conjecture, which gives n < 9.3 x 10^7,
  and computations below; its Lean form assumes a corollary of that theorem,
  bounds for Chebyshev's function and witnesses for the finite check.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

**Theorem 1.1** (p. 4). In positive integers $n,m$, the equation $n!+1=m^2$
has exactly three solutions: $(n,m)=(4,5)$, $(5,11)$ and $(7,71)$.

This is the statement of
[[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]] with the
answer yes. The problem's page gives no range for $n$; the theorem takes $n$
positive, and $n=0$ gives $0!+1=2$, which is not a square, so the two
statements agree.

*In Lean.* The theorem
`target10_brocard_generalized_powers_and_shift_classification`, in
`lean/BrocardFactorial/BrocardAssembly.lean` at the commit the
[[factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/_index|card]]
names, states in its first conjunct that for all natural numbers $n,m\ge1$,
$n!+1=m^2$ holds exactly when $(n,m)$ is $(4,5)$, $(5,11)$ or $(7,71)$. It
does so under three hypotheses: explicit bounds for Chebyshev's $\theta$, a
proposition `EMWExternalInput` that stands for a corollary of OpenAI's
manuscript, and the existence of a modular witness for each case of the
finite check. The tree proves none of the three. The signature begins:

```lean
public theorem target10_brocard_generalized_powers_and_shift_classification
    (hBKLNW : BKLNWBounds chebyshevTheta)
    (hEMW : EMWExternalInput)
    (hSweep : FiniteSweepWitnesses 35 100000000 35 100000) :
    (∀ n m : ℕ, 1 ≤ n → 1 ≤ m →
      (Nat.factorial n + 1 = m ^ 2 ↔
        (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71))) ∧
```

Three further conjuncts state Theorem 1.2; of Theorem 1.4(2) only its final
bound $|M-n!|>(n!)^{1/10000}$, without the intermediate bound of (1.12), the
asymptotic or the cutoff (1.13); Theorem 1.4(3); and the $17$ solutions of
Theorem 1.4(4). The first conjunct matches the problem for $n\ge1$; $m=0$ is
impossible since $n!+1\ge2$. The theorem
`BrocardFactorialTarget.brocard_problem_and_factorial_powers_theorems` of
`lean/RegistryChallenge.lean`, in the two later commits the card names, has
as its last conjunct an implication from the same three hypotheses, written
inline as `bklnwBounds`, `emwExternalInput` and `finiteSweepWitnesses`, to
Theorems 1.1 and 1.2 and Theorem 1.4(4). An earlier conjunct, assuming only
the first two, states Theorem 1.3(2) and (3) and Theorem 1.4(1) to (3), with
the intermediate bound of (1.12) and the cutoff (1.13).

**Source.** D. Goel, *Brocard's (1876) Problem Solved: Only Three Solutions
Exist*, preprint, version 1.11, 15 December 2026, 19 pp.; Theorem 1.1, p. 4;
proof, p. 10, with Section 2, pp. 5--10, and Proposition 4.1, p. 12. The
[[factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/_index|card]]
names the edition read and the commits.

**Read status.** Claims checked: the statement was read clause by clause on
the Zenodo PDF and the TeX source, and the Lean signature and its three
hypotheses as text at the commit. Nothing was built or run, and the use of
OpenAI's manuscript was not checked against it. The result is recorded as
stated, not as verified here.

## Proof pointer

*The cutoff* (Section 2 and p. 10). If $n!+1=m^2$, then $n!+1$ is powerful:
every prime that divides it divides it at least twice. Proposition 2.4 bounds
the weight of the repeated primes of $n!+\sigma$ by $(\log n!)/6+T(n)+4$ over
$Q=1-\sqrt{5/8}>1/6$, using Theorem 3.5 of OpenAI's manuscript on a twelfth
root of $-\sigma/n!$ over $\mathbb Q(\sqrt3)$. Lemma 2.5 bounds $T(n)$ by
values of Chebyshev's $\theta$, and the bounds of Broadbent, Kadiri, Lumley,
Ng and Wilk give Theorem 1.3(3): $n<9.3\times10^7$.

*Below the cutoff* (p. 10). The range lies inside Berndt and Galway's check
of $8\le n\le10^9$. Independently, Proposition 4.1 (p. 12) excludes each
$8\le n\le10^8$: exact arithmetic for $n\le34$, and for $35\le n\le10^8$ a
prime among the first $48$ above $10^8$ modulo which $n!+1$ is not a square,
with a second check by $48$ primes above $100{,}002{,}000$. The paper
attributes this to the author's C program, whose recorded output reports no
survivors. The cases $1\le n\le7$ are inspected directly.

*In Lean.* Target 10 combines theorems of the tree for $n\le34$, the
soundness of the modular witnesses and the cutoff, which it derives from
`hBKLNW` and `hEMW`, and takes the cases $35\le n\le10^8$ from `hSweep`.

*OpenAI's development.* No Lean declaration of it is used. The input is
Theorem 3.5 of the manuscript on the Erdős–Mollin–Walsh conjecture. OpenAI's
scope note says that the formalization in its repository does not cover the
main results of that manuscript, and no Lean proof of Theorem 3.5 was
found.

## Dependencies

Theorem 3.5 and Section 15 of OpenAI, *The Erdős–Mollin–Walsh conjecture
and gaps in powerful progressions* (preprint, 14 December 2026), unrefereed,
with no Lean proof found and no card in this library; in the Lean form it is
the hypothesis `EMWExternalInput`, which stands for a corollary of Theorem 3.5
that also draws on Section 15. The bounds for $\theta$ of Broadbent, Kadiri,
Lumley, Ng and Wilk, the hypothesis `BKLNWBounds` in Lean. Berndt and
Galway's computation, or the paper's Proposition 4.1 and the C program behind
it, the hypothesis `FiniteSweepWitnesses` in Lean. Proposition 2.4, Lemma 2.5
and Theorem 1.3 of the paper, which have no pages here.

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: the
  theorem is the problem's statement with the answer yes; its Lean form
  assumes the input from OpenAI's manuscript, the bounds for $\theta$ and the
  finite check.
