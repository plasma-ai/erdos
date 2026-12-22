---
name: integer_sequences/xu_2026_erdos_689_lean/eventual_double_cover
title: Erdos689.Palomar.eventual_double_cover
desc: |
  For each sufficiently large $n$, one class per prime $p\le n$ suffices
  to cover every integer from $1$ through $n$ at least twice.
created: 2026-12-22T03:23:44Z
updated: 2026-12-22T03:23:44Z
---

***

**Source.**
[[integer_sequences/xu_2026_erdos_689_lean/_index|Xu's Lean development]],
`erdos-689/Challenge.lean`, lines 21–25, and the theorem of the same
name in `erdos-689/Solution.lean`.

**Statement.** There is a natural number $N$ such that for every
natural number $n\ge N$ one can choose $a:\mathbb N\to\mathbb N$
so that every integer $1\le m\le n$ satisfies

$$
\#\{p\le n:p\text{ prime},\ m\equiv a(p)\pmod p\}\ge2.
$$

The function may depend on $n$. All $m$ in the interval share it.
Reducing $a(p)$ modulo $p$ gives one class for each prime, and the
count uses distinct primes. Conversely, take the least nonnegative
representative of each chosen class and set $a$ to zero elsewhere.

**Proof pointer.** `Solution.lean` applies
`Erdos689.erdos_689_original_statement` in
`Proofs/ActualOfficialSolution433.lean`. This follows from
`officialStatement_unconditional` in
`Proofs/ActualMajorArcFinalCoupling433.lean`.
The construction in `PROOF_GUIDE.md` starts with the odd class modulo
$2$, nonzero classes at a fixed finite set of auxiliary primes and
zero classes elsewhere. A reserve prime $P$ has all its multiples in
$[1,n]$ covered twice by auxiliary classes. This frees its class to
cover both $2A$ and $2B$ when $B-A=P$ and each needs another hit.

Form edges $(A,B,P)$ of this kind with $A=aq$ and $B=2du$, where
$a,d$ divide the product of the auxiliary primes and $q,u$ are primes.
Fourier analysis gives a lower bound for the number of suitable triples
of primes $q,u,P=2du-aq$. Sieve bounds control the maximum degree
$\Delta$ in the three parts. Take a maximal matching of size $M$.
Every edge meets at least one of its $3M$ vertices, so the total
number of edges is at most $3\Delta M$.

The matching uses distinct reserve primes and distinct targets. The
two target sets are disjoint since $A$ is odd and $B$ is even. With
$D$ missing hits initially and $R$ reserve primes, the estimates give
$D\le R+M$ for large $n$. The pairs supply at least $2M$ hits at a
cost of $M$ primes. The remaining $R-M$ primes suffice to supply the
remaining hits one at a time.

**Read status.** Proof verified for `Erdos689.Palomar.eventual_double_cover`.
The
[[integer_sequences/xu_2026_erdos_689_lean/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 checked its complete dependency closure. The
[[integer_sequences/xu_2026_erdos_689_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
compared the challenge directly with the problem and claim statements.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0689/_index|Problem 689]].
  Both endpoints count. The theorem gives no explicit threshold and
  makes no assertion for higher multiplicities.
