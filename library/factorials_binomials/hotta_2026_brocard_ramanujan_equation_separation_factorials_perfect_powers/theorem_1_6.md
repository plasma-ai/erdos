---
name: factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/theorem_1_6
title: "Theorem 1.6: square shifts of n!, with 310 solutions for a up to 10^4"
desc: |
  States that every solution of n! + a^2 = y^2 in positive integers with n at
  least 10^5 has n! < a^38, and that for 1 <= a <= 10^4 there are exactly 310
  triples (n, a, y), all with n <= 16; deduced on paper from a cyclic height
  inequality of OpenAI's Lean development and a search below n = 8000.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

**Theorem 1.6** (p. 2). Let $n,a,y$ be positive integers with $n!+a^2=y^2$.

1. If $n\ge10^5$, then $n!<a^{38}$.
2. For $1\le a\le10^4$ there are exactly $310$ triples $(n,a,y)$, and all of
   them have $n\le16$.

The paper gives (p. 12) the number of triples for each $n$: $2,4,9,18,35,51,
64,66,33,17,6,4,1$ for $n=4,\dots,16$, and none for $n\le3$ or $n\ge17$. It
says that the list agrees entry by entry with Appendix A of the author's
earlier preprint by inter-universal Teichmüller theory (version 1), and that
part 1 strengthens the exponent $100$ of Theorem 2 of version 2 of that
preprint. Neither version of that preprint was read. The list itself is not
printed; the paper says it is kept outside the Hexagon deposit.

With $a=1$ the equation is that of
[[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/theorem_1_1|Theorem 1.1]],
which the paper proves separately. Part 2 gives only a total count and the
bound $n\le16$, so it does not by itself say which of the triples have $a=1$.
Hartley's Theorem K
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|card]])
states the same count of $310$ for $a\le10^4$, and Hartley notes the
agreement.

**Source.** K. Z.-U. Hotta, *The Brocard–Ramanujan Equation and the
Separation of Factorials from Perfect Powers*, preprint dated 15 December 2026,
13 pp.; Theorem 1.6, p. 2; proof, p. 9; the search, Section 8, p. 12. The
[[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/_index|card]]
names the edition read.

**Read status.** Claims checked: the statement and the table of counts were
read clause by clause on the Hexagon PDF and its TeX source. The proof was
read for its structure; the margins were not recomputed, the search was not
rerun, and nothing was built or run. The result is recorded as stated, not as
verified here.

## Proof pointer

*A coprime pair* (p. 9). Suppose $a^2\le n!$. With $h=\gcd(y-a,y+a)$, put
$B=(y-a)/h$ and $C=(y+a)/h$. Then $P=BC=n!/h^2$, $A=2a/h$ and
$C\le(1+\sqrt2)\sqrt P$, so
[[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/proposition_4_2|Proposition 4.2]]
applies. Dividing $n!$ by $h^2$ raises the weight by at most $0.336\log h$,
and the terms in $\log h$ then have a negative coefficient, which gives the
paper's inequality (18): $0.069\log n!<F_E(n)+\tfrac23\log(2a)+20$.

*Part 1.* If $n\ge10^5$ and $n!\ge a^{38}$, then $\log a\le(\log n!)/38$, and
(18) fails by the bounds for $F_E(n)/n$ from the proof of
Lemma 5.1; the paper reports positive margins at $n=10^5$ and $n=10^8$ that
increase with $n$.

*Part 2.* If $a\le10^4$ and $n\ge8000$, then $\tfrac23\log(2a)<2\log(4n)$ and
(18) contradicts Lemma 5.1. Below $8000$ the paper reports a search: every
$a\le10^4$ for $n\le17$, and for $18\le n<8000$ a single test, since only the
square $r^2$ with $r=\lfloor\sqrt{n!}\rfloor+1$ can lie in
$(n!,n!+10^8]$.

*OpenAI's development.* It enters only through Proposition 4.2.

## Dependencies

[[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/proposition_4_2|Proposition 4.2]],
and through it Theorem 2.1 of the paper, taken from
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|Cyclic.Global]]
of OpenAI's unrefereed development. Lemma 5.1 of the paper and the bounds for
Chebyshev's $\theta$ of Rosser and Schoenfeld. The search below $n=8000$, a
computation the paper reports and does not publish.

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: with
  $a=1$ the equation is the problem's; part 2 bounds its solutions by
  $n\le16$ without listing them, and Theorem 1.1, proved separately by the
  same route, lists them.
