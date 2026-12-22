---
name: divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_1
title: Theorem 1
desc: |
  Five is the least universal eventual bound. Bowes also claims that for
  every $C>2\sqrt3$ arbitrarily large nonsquares attain it.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T03:05:59Z
---

***

**Source.**
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/_index|Bowes]],
p. 1, Theorem 1, and `Erdos887Verification.optimal` and `attained` in
`Erdos887.lean`.

**Statement.** Let $D_C(n)$ count the divisors $d$ of a positive integer
$n$ with $\sqrt n<d<\sqrt n+Cn^{1/4}$. For every $C>0$ there is an
$N(C)$ such that $D_C(n)\le5$ for $n\ge N(C)$. Five is the least
universal eventual bound. Bowes also claims that for each $C>2\sqrt3$
there are arbitrarily large nonsquares $n$ with $D_C(n)=5$.

**Proof pointer.** Section 2 puts $s=\lfloor2\sqrt n\rfloor$. The
integers $a=d+n/d-s$ increase strictly with the divisors in the window
and lie in $(0,C^2+1)$. Each makes $(s+a)^2-4n$ an integer square. For six
offsets,
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_2|Theorem 2]]
would give only finitely many polynomials and hence finitely many $n$,
since their discriminants are $16n$.

For sharpness, Section 6 takes solutions of $j(j+1)=3k(k+1)$ with
unbounded $k$, sets $M=3k(k+1)-3$ and factors $n=M^2-9$ in five ways.
The largest upper factor is $M+6k+9$ and its excess over $\sqrt n$,
divided by $n^{1/4}$, tends to $2\sqrt3$. The upper bound is needed for
equality, while the family alone is intended to give at least five.

**Formalization.** In the registered `Solution.lean`, `Erdos887.sharp`
proves leastness, `Erdos887.erdos_887.parts.i` gives the upper bound
and `Erdos887.erdos_887.parts.ii` gives existence. Failure of the bound
four gives a fixed $C_0>0$ with $D_{C_0}(n)\ge5$ for arbitrarily large
$n$. For each $C\ge C_0$, monotonicity and the upper bound beyond
$N(C)$ then give $D_C(n)=5$ for arbitrarily large $n$. This argument
places no upper bound on $C_0$ and imposes no nonsquare condition.

In `Erdos887.lean` the proof of `Erdos887.erdos887` uses
`Erdos887.exact_five` at $C=2\sqrt3+1$ to rule out smaller bounds.
The conclusion of `sharp` leaves the value of $C_0$ unspecified.

**Read status.** Claims checked on pp. 1, 2 and 6 and in the Lean
statements. The
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/evidence/verify/replay_receipt|kernel replay]]
and
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 establish the least uniform bound. The stronger assertion
for nonsquares occurs in `Erdos887Verification.attained`, outside the
three registered targets.

**Bears on.** The upper bound alone answers
[[../wiki/problems/divisors/E0887/_index|Problem 887]] affirmatively.
