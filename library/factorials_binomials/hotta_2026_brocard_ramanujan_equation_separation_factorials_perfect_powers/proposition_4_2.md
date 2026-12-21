---
name: factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/proposition_4_2
title: "Proposition 4.2: a bound for a coprime pair by its prime multiplicities"
desc: |
  States that distinct coprime positive integers B, C with max(B, C) at most
  3 sqrt(BC) satisfy 0.069 log(BC) < W_E(BC) + (2/3) log|C - B| + 20, where
  W_E weights each prime of BC by its multiplicity alone; deduced on paper by
  applying a cyclic height inequality from OpenAI's Lean development twice.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

For a row $L=(L_1,\dots,L_{10})$ put $L_0=0$ and $L_m=L_{10}$ for $m>10$, and
for a positive integer $X$ put $W_L(X)=\sum_{p\mid X}L_{v_p(X)}\log p$. The
row $E$ is given (p. 6) by
$1000E_m=736,472,400,328,270,230,199,173,154,138$ for $m=1,\dots,10$.

**Proposition 4.2** (p. 7). Let $B,C$ be distinct coprime positive integers,
and put $P=BC$ and $A=|C-B|$. If $\max\{B,C\}\le3\sqrt P$, then
$$
0.069\log P<W_E(P)+\tfrac23\log A+20.
$$
For consecutive integers $A=1$, so the term in $\log A$ vanishes.

The weight $W_E(P)$ depends only on the multiplicities of the primes of $P$,
not on how they split between $B$ and $C$. The term $\tfrac23\log A$ depends on
the split: $(5,6)$ and $(3,10)$ both have $P=30$, with $A=1$ and $A=7$. So
only for consecutive integers is the bound a function of the multiplicities
alone. The paper uses it with $P=n!/4$ for
[[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/theorem_1_1|Theorem 1.1]],
$P=2n!$ for its Theorem 1.4, $P=n!/h^2$ for
[[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/theorem_1_6|Theorem 1.6]],
and $P=S_n/4$ for its Theorem 1.5.

*Products of two consecutive integers.* The paper does not consider
$n!=x(x+1)$. Hartley's preprint
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|card]])
says that its Theorem B, $n!=x(x+1)$ only for $n=2,3$, also follows from this
proposition. In this library's reading, not reviewed, the proposition gives
part of it: with $B=x$, $C=x+1$ and $P=n!$ the hypothesis holds and $A=1$, and
since $W_E(n!)\le F_E(n)$ (p. 8) the conclusion contradicts Lemma 5.1 for
every $n\ge8000$. Below $8000$ another check is needed, of whether $4n!+1$ is
a square; the paper reports square-root tests only of $n!+1$ and $8n!+1$
(p. 12), so it does not close that range.

**Source.** K. Z.-U. Hotta, *The Brocard–Ramanujan Equation and the
Separation of Factorials from Perfect Powers*, preprint dated 15 December 2026,
13 pp.; Proposition 4.2 and its proof, p. 7, with Section 3, pp. 4--6, and
Lemma 4.1, p. 6. The
[[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/_index|card]]
names the edition read.

**Read status.** Claims checked: the statement and the row $E$ were read
clause by clause on the Hexagon PDF and its TeX source. The proof was read for
its structure; the local estimates of Section 3 and the tables of Lemma 4.1
were not recomputed, and nothing was built or run. The result is recorded as
stated, not as verified here.

## Proof pointer

*The point* (Section 3, p. 4). Put $\alpha=\sqrt C+\sqrt B$,
$\beta=\sqrt C-\sqrt B$ and $t=\alpha/\beta$. Changing a sign of a square root
sends $t$ to $t^{-1}$, $t\ne\pm1$, and $\alpha\beta=C-B$. The archimedean size
gives $A_*=H/3+10$ with $H=\log\max\{B,C\}$. Since $\alpha+\beta=2\sqrt C$
and $\alpha-\beta=2\sqrt B$, the smaller of the valuations of $\alpha$ and
$\beta$ at a finite place is at most $v(2)$, so $b_p=\tfrac23\mathbf 1_{p=2}$
serves. The rest of Section 3 computes an admissible gain at each prime of $P$
from its multiplicity, and bounds the cost at the primes outside $P$ other
than $2$ and $3$ by $\tfrac23\log A$.

*Averaging* (Section 4, pp. 6--7). A prime of $P$ tends to gain more when it
divides the first entry of the pair. Each application of Theorem 2.1 fixes one
algebraic point for all primes, so the paper takes $q=13/4$, applies the
theorem to $(B,C)$ and to $(C,B)$, and averages the two global bounds. By
Lemma 4.1 a prime of multiplicity $m$ then gains at least $0.23567m-E_m$ on
average; at $p=3$ the estimates of Section 3 lose less than $3$ against this.
That loss, the costs at $2$, the constant $10$ of $A_*$ and the constants of
Theorem 2.1 sum to less than $19$ (the paper's inequality (13)), which gives
$$
0.23567\log P-W_E(P)\le H/3+\tfrac23\log A+19.
$$
The hypothesis $\max\{B,C\}\le3\sqrt P$ gives $H/3\le(\log P)/6+(\log3)/3$,
and $0.23567-1/6>0.069$.

*OpenAI's development.* The proof uses Theorem 2.1 of the paper, its
specialization of the Lean statement `Cyclic.Global` of OpenAI's development
for Beal's conjecture.

## Dependencies

Theorem 2.1 of the paper, taken from
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|Cyclic.Global]]
of OpenAI's development at commit `d8a83e95f2784780115951f4e26343f0de305676`
(unrefereed; the specialization was not checked against the Lean source).
Lemma 4.1 and the local estimates of Section 3 of the paper, which have no
pages here.

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: the
  proposition is the analytic step of
  [[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/theorem_1_1|Theorem 1.1]].
- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: Hartley
  says it gives $f(n)=1$ only for $n=2,3$; by the reading above it excludes
  $n!=x(x+1)$ for $n\ge8000$, and the range below needs a check the paper does
  not report.
