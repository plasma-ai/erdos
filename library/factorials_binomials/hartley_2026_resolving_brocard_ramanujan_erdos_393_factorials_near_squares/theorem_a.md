---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a
title: "Theorem A: n! + 1 = m^2 only for n = 4, 5 and 7"
desc: |
  States that n! + 1 = m^2 in nonnegative integers holds only for (n, m) =
  (4, 5), (5, 11) and (7, 71), the Brocard-Ramanujan statement, deduced from a
  height inequality taken from OpenAI's Lean development for Beal's conjecture
  and a residue check of the n up to 7,981.
created: 2026-12-18T22:31:35Z
updated: 2026-12-21T03:10:22Z
---

***

## Statement

**Theorem A** (p. 3). In integers $n,m\ge0$, the equation $n!+1=m^2$ has
exactly three solutions: $(n,m)=(4,5)$, $(5,11)$ and $(7,71)$.

This is the statement of
[[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]] with the
answer yes. The paper does not present it as first: it says (p. 1) that
Berish, Hotta and Tariolle each derived it from the same inequality within a
day of OpenAI's release, and (p. 2) that its own argument differs in writing
the loss term exactly, which lowers the analytic cutoff to $7{,}981$.

**Source.** J. S. Hartley, *Resolving Brocard–Ramanujan and Erdős 393:
factorials near squares and products of nearby integers*, preprint dated 17
December 2026, 23 pp.; Theorem A, p. 3; proof, p. 7, with Sections 2 to 5,
pp. 5--7. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|card]]
names the edition read.

**Read status.** Claims checked: the statement was read clause by clause on
the print. The card records how far the proof was read and why the result is
recorded as stated, not as verified here.

## Proof pointer

*The inequality* (Section 2, p. 5). For integers $x,t\ge0$ the paper defines a
weight $g(x,t)$: $\min(0,x/6-1)$ for $x>0$; and for $x=0$ the values $0$,
$0.40t$, $0.44t$, $0.46t$ according as $t<3$, $3\le t<5$, $5\le t<12$,
$t\ge12$. With $G(X)=\sum_pg(v_p(X),v_p(X-1))\log p$, Proposition 2.1 states
$G(X)\le\tfrac13\log|X|+5$ for every integer $X\notin\{0,1\}$ with
$\log|X|\ge27$. The paper takes it from Proposition 2 of Berish's note and
says that it follows from the height inequality of OpenAI's Lean development
that it calls `Cyclic.Global`; it reports a check of four constants against
that source and gives no further proof.

*Two orientations* (Lemma 3.1, p. 5). For an integer $X$ with $\log|X|\ge27$
and $\log|X-1|\ge27$, applying the inequality to $X$ and to $1-X$ and adding
gives, for $k_p=v_p(X(X-1))$,

$$\tfrac{19}{150}\log|X(X-1)|\le10+\sum_p\Delta(k_p)\log p,$$

where $\Delta(k)=0.46k-g(k,0)-g(0,k)$ vanishes at $k=0$ and for $k\ge12$ and
is at most $476/300$. Only the multiplicities of the product $X(X-1)$ enter,
not how its primes split between the two factors.

*The loss for a factorial* (Lemma 4.1 and Proposition 4.2, p. 6). For $a>144$
a prime $p>a/12$ has $v_p(a!)=\lfloor a/p\rfloor$, so the loss
$S(a)=\sum_{p\le a}\Delta(v_p(a!))\log p$ is a combination of the eleven
differences $\theta(a/j)-\theta(a/(j+1))$, $1\le j\le11$. Proposition 4.2(1)
states $\tfrac{19}{150}(\log a!-\log4)>10+S(a)$ for every $a\ge7{,}982$: for
$a\ge10^6$ from $\theta(a)\le(1+2\cdot10^{-8})a$, and below $10^6$ by a
computation in double precision at every $a$.

*The deduction* (p. 7). If $n!+1=m^2$ with $n\ge2$, then $m$ is odd and
$X=(m+1)/2$ has $X(X-1)=n!/4$. For $n\ge7{,}982$ the loss in Lemma 3.1 is
$S(n)$, which contradicts Proposition 4.2(1). The $n\le7{,}981$ other than
$4$, $5$ and $7$ are excluded by a prime $p>n$ modulo which $n!+1$ is a
quadratic non-residue (Section 5, p. 7). The paper reports that computation,
which it ran for every $n\le49{,}151$, and says two independently written
programs made it.

*In Lean.* The target `brocard_ramanujan` of the tree's `Challenge.lean`
states that a natural number $n$ has $n!+1$ a square exactly when $n$ is $4$,
$5$ or $7$. The paper's Appendix A (p. 21) says the formal proof does not use
Proposition 2.1: it uses a height bound for a pair of consecutive integers,
the cutoff $10^6$ and a kernel-checked scan of $8\le n<10^6$. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/_index|evidence folder]]
holds the Lean tree. In the Linux replay of 2026-12-21 the target passed
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt_2|receipt]]).
A graded statement review of 20 December found that the target states
Theorem A and answers Problem 398 in full, reading the square root as an
integer
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity/grade|grade]]).

## Dependencies

Proposition 2.1 of the paper, which it cites as Proposition 2 of A. Berish, *A
proof of the Brocard–Ramanujan conjecture* (Azerite Labs AZL-2026-002,
version 2, 15 December 2026), and through it the height inequality of OpenAI's
Lean development for Beal's conjecture. Neither is refereed. Berish's
proposition has
[[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/proposition_2|its own page]]
and OpenAI's inequality
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|its own page]];
the OpenAI files that the paper's tree vendors are inside the card's evidence
archive. Lemmas 3.1
and 4.1 and Proposition 4.2 of the paper, which have no pages here. The bound
$\theta(x)\le(1+2\cdot10^{-8})x$ of Broadbent, Kadiri, Lumley, Ng and Wilk, as
the paper cites it. Two computations that the paper reports: the evaluation of
Proposition 4.2 below $10^6$ and the residue check of the small $n$.

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: the
  theorem is the problem's statement with the answer yes. The paper credits
  Berish, Hotta and Tariolle with earlier derivations of it.
- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: with
  Theorems B and C it gives the $n$ with $f(n)\le2$
  ([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_d|Theorem D]]).
