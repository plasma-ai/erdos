---
name: integer_sequences/wang_2026_proposed_solution_erdos_problem_486/theorem_1_1
title: "Theorem 1.1 on failure of logarithmic density for a fixed sieve"
desc: |
  Wang constructs one fixed system of delayed congruences whose survivors have
  lower logarithmic density at most 177/200 and upper logarithmic density at
  least 49/50.
created: 2026-12-22T03:33:51Z
updated: 2026-12-22T03:33:51Z
---

# Theorem 1.1 on failure of logarithmic density for a fixed sieve

***

**Source.** Shouqiao Wang, *A Proposed Solution to Erdős Problem 486*,
the 22 July 2026 revision on the
[[integer_sequences/wang_2026_proposed_solution_erdos_problem_486/_index|source card]].
Equation (1.1) and Theorem 1.1 are on p. 1. The proof is in §§2–4,
pp. 2–9.

## Statement

For an infinite set $A$ of positive integers, choose one set of forbidden
residues $X_q\subseteq\mathbb Z/q\mathbb Z$ for each $q\in A$. A positive
integer $m$ survives if $m\bmod q\notin X_q$ for every $q\in A$ with
$q<m$. Write $B$ for the set of survivors. For real $x>1$ put

$$
L_B(x)=\frac{1}{\log x}\sum_{\substack{m\in B\\m<x}}\frac1m,
$$

where the logarithm is natural. **Theorem 1.1** gives a choice of $A$
and all the $X_q$, independent of $x$, for which

$$
\liminf_{x\to\infty}L_B(x)\le\frac{177}{200}
<\frac{49}{50}\le\limsup_{x\to\infty}L_B(x).
$$

## Proof sketch

At each sufficiently large scale $Q=2^j$, Lemma 3.4 (p. 7) gives at
least $3Q/8$ distinct integers in $[11Q/10,19Q/10]$ to exclude. Each is
assigned its own residue modulo some $q\in[19Q/20,21Q/20]$, so the test
is already active there. At each scale the union of all the resulting
residue classes covers a fraction of a period that is summable over $j$.
Fix a block for each such $j$ and start far enough out that the sum is
below $1/100$.

For a nonempty finite collection of these blocks, count the surviving
classes modulo the least common multiple $L$ of the moduli. If $r$
survive, the corresponding union of cylinders has Haar measure $r/L$.
This is the natural density of its trace on the positive integers.
The trace itself is countable and has Haar measure zero. Beyond the
largest modulus the survivors agree with the trace. Thus the finite
system's logarithmic average tends to $r/L>99/100$ by Lemma 2.1
(pp. 2–3). With no blocks the average tends to one.

With earlier blocks fixed, take the next run of scales $a,\ldots,2a$
so late that the earlier average at $2^{a-1}$ is at least $49/50$.
Every new modulus exceeds this cutoff. Distinct scales have disjoint
modulus ranges, so grouping residues at equal moduli fixes each $X_q$
permanently. Every run supplies new moduli. These facts give one
infinite system with all the high averages in (4.2)–(4.4), pp. 8–9.

At $2^{2a+1}$ the excluded integers of the run are all below the cutoff.
Their intervals are disjoint and each scale removes harmonic mass at
least $(3/8)/(19/10)=15/76$ from the sum over all integers. Dividing
by $(2a+1)\log 2$, the $a+1$ scales remove more than $1/8$. The full
average is below $101/100$ by (4.1), giving the bound $177/200$ in
(4.5)–(4.6), p. 9.

## Dependencies

Lemma 3.1 (pp. 3–4) uses Bertrand's postulate to choose primes for the
moduli. Lemma 3.2 (pp. 4–5) uses McDiarmid's inequality for the fraction
of selected integers. Lemma 3.3 (pp. 5–6) uses Hoeffding's inequality
for the independent labels at a fixed residue. The candidate events may
share labels. The proof conditions on the labels at that residue and
bounds the union of the remaining events by a sum.

**Read status.** Proof verified for Theorem 1.1. The
[[../wiki/problems/divisors/E0486/claims/evidence/verify/whole_claim/report|independent review]]
and
[[../wiki/problems/divisors/E0486/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 UTC cover the full written deduction. The three
outside inputs were checked at statement and application level using
the Stanford notes (p. 1), Warnke (Theorem 1, p. 2) and Hoeffding
(Theorem 1, p. 15). The
[[../wiki/problems/divisors/E0486/claims/evidence/verify/whole_claim/_index|review record]]
identifies the editions. The cited proofs and the Lean developments
are outside this verification.

## Bears on

- [[../wiki/problems/divisors/E0486/_index|Problem 486]] has a negative
  answer. The construction allows many residues per modulus. It gives
  no answer under a restriction to one residue per modulus.
