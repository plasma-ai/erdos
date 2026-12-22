---
name: integer_sequences/li_2026_erdos_971_lean/erdos_971
title: "Erdos971.erdos_971"
desc: |
  Li proves that for all large $d$ at least $C\phi(d)$ distinct
  reduced classes have least prime above $(1+c)\phi(d)\log d$,
  with $c,C>0$ independent of $d$.
created: 2026-12-22T04:48:32Z
updated: 2026-12-22T04:48:32Z
---

***

**Source.** Shisheng Li,
[[integer_sequences/li_2026_erdos_971_lean/_index|Erdős Problem 971 in Lean]],
[`Erdos971/Statement.lean`, lines 15–23](https://github.com/daizisheng/erdos-971-lean/blob/5221258c2b44143832605ee77378224b9bbe8685/Erdos971/Statement.lean#L15-L23)
and [`Erdos971/Main.lean`, line 46](https://github.com/daizisheng/erdos-971-lean/blob/5221258c2b44143832605ee77378224b9bbe8685/Erdos971/Main.lean#L46),
`Erdos971.erdos_971`.

## Statement

There are real constants $c,C>0$ and an integer $D\ge2$ such that
for every integer $d\ge D$ at least $C\phi(d)$ of the residues
$0\le a<d$ with $\gcd(a,d)=1$ satisfy

$$
p(a,d)>(1+c)\phi(d)\log d.
$$

Here $p(a,d)$ is the least prime congruent to $a$ modulo $d$,
including $a$ itself if prime. The logarithm is natural.

## Proof pointer

Fix a sufficiently large integer $u$. Set $x=\phi(d)\log d$ and
$z=x^{1/u}$. In each reduced class count the primes in $(z,x]$
and the positive integers up to $x$ with no prime factor below $z$.
Call the counts $N$ and $W$, respectively, so $N\le W$. Take
expectations over the reduced classes modulo this one $d$.
In [`Moments.lean`](https://github.com/daizisheng/erdos-971-lean/blob/5221258c2b44143832605ee77378224b9bbe8685/Erdos971/Moments.lean)
Li uses sieve estimates and the Bombieri–Vinogradov theorem to
show that for a fixed $B>0$ and all sufficiently large $d$

$$
\mathbb E[(N-1)W]\ge\tfrac12,\qquad \mathbb E[W^3]\le B.
$$

Put $R=\max(N-1,0)$, the count of primes in the class after the
first in the interval. Since $N-1\le R\le W$, Cauchy–Schwarz gives

$$
\tfrac14\le (\mathbb E[RW])^2
\le \mathbb E[R]\,\mathbb E[RW^2]\le B\,\mathbb E[R].
$$

The prime number theorem gives $\mathbb E[N]\to1$. Hence
$\mathbb P(N=0)=1-\mathbb E[N]+\mathbb E[R]\ge1/(4B)-o(1)$.
This is the step in [`Occupancy.lean`](https://github.com/daizisheng/erdos-971-lean/blob/5221258c2b44143832605ee77378224b9bbe8685/Erdos971/Occupancy.lean)
that turns a count of primes sharing a class with a smaller prime
in the interval into a lower bound for the number of empty classes.

The primes up to $z$ reach at most $o(\phi(d))$ classes. Those
in $(x,(1+c)x]$ reach at most $(c+o(1))\phi(d)$ classes.
Taking $c=1/(32B)$ leaves at least $\phi(d)/(16B)$ reduced
classes with no prime up to $(1+c)x$. Dirichlet's theorem gives
a prime in each, so the least prime exceeds the cutoff.

**Read status.** Proof verified for `Erdos971.erdos_971` by the
[[integer_sequences/li_2026_erdos_971_lean/evidence/verify/replay_receipt|kernel replay]]
and the statement reviews of 22 December 2026. The
[[integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/grade|first graded review]]
covered the problem and claim excerpts. A
[[integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/erdos_971/report|second reviewer]]
compared the challenge and both local definitions with those excerpts
and the complete Statement above. The
[[integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/erdos_971/grade|independent grade]]
confirms the match for all three texts.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0971/_index|Problem 971]].
  The two fixed constants work for every sufficiently large modulus,
  including composite moduli.
