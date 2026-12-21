---
name: factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/theorem_1
title: "Theorem 1: n! + 1 = m^2 only for n = 4, 5 and 7"
desc: |
  States that n! + 1 = m^2 in nonnegative integers holds exactly for (n, m) =
  (4, 5), (5, 11) and (7, 71), deduced from a height inequality of OpenAI's
  Lean development for Beal's conjecture, a cutoff n < 49,152 and a modular
  certificate for the smaller n.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

**Theorem 1** (version 2, p. 1). For nonnegative integers $n$ and $m$, the
equation $n!+1=m^2$ holds if and only if $(n,m)$ is one of $(4,5)$, $(5,11)$
and $(7,71)$.

This is the statement of
[[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]] with the
answer yes. Theorem 1 of version 1 (p. 1) has the same conclusion under a
hypothesis: the dihedral comparison and local estimates of OpenAI's
manuscript on Beal's conjecture, in the form of that version's inequality
(1), which neither the note nor its supplement proves.

**Source.** A. Berish, *A Proof of the Brocard–Ramanujan Conjecture*,
version 2, preprint dated 15 December 2026, 8 pp.; Theorem 1, p. 1; proof,
p. 7, from Proposition 4 (p. 6) and the certificate of Section 5 (pp.
6--7). The
[[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/_index|card]]
names the edition read and maps the labels of version 1.

**Read status.** Claims checked: the statement was read clause by clause on
the print and the TeX source of both versions. The card records how far the
proof was read and why the result is recorded as stated, not as verified
here.

## Proof pointer

*Two signs* (Section 1, p. 1). If $n\ge2$ and $n!+1=m^2$, then $m$ is odd,
and $U=(m+1)/2$, $V=(m-1)/2$ are coprime with $U=V+1$ and $4UV=n!$. For
$X=U$ the pair $(|X|,|X-1|)$ is $(U,V)$, and for $X=-V$ it is $(V,U)$. So
the sum $G(U)+G(-V)$ of the weighted sums of
[[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/proposition_2|Proposition 2]]
has, at each prime $p$, the coefficient $F(k)=g(k,0)+g(0,k)$ with
$k=v_p(UV)$, which $n!$ determines.

*The weight* (Section 3, pp. 4--5). $F(k)=0.46k$ for $k\ge12$. The weight
$W(k)=\sum_{a\mid12}c_a\lfloor k/a\rfloor$ with
$(c_1,c_2,c_3,c_4,c_6,c_{12})=(1.30,-1,-2.21,-0.40,0.16,0.12)$ has period
twelve, is nonnegative and satisfies $F(k)+W(k)\ge0.46k$, both read off one
period. Lemma 3 combines this with Proposition 2 into
$\tfrac{19}{150}\log(UV)\le C(n)+16$ for $n\ge49{,}152$, where
$C(n)=\sum_{d\le n}W(\lfloor n/d\rfloor)\Lambda(d)$; the step uses that a
prime $p$ with $\lfloor n/p\rfloor<14$ has $v_p(n!)=\lfloor n/p\rfloor$.
Proposition 2 is applied to $X=U$ and $X=-V$ only when $\log(UV)>60$, where
$U\le2V$ gives $\log U\ge\log V>27$; when $\log(UV)\le60$ the bound follows
from $C(n)\ge0$.

*The cutoff* (Section 4, pp. 5--6). Since
$\lfloor\lfloor n/d\rfloor/a\rfloor=\lfloor n/(ad)\rfloor$, $C(n)$ equals
$\sum_{a\mid12}c_a\log(\lfloor n/a\rfloor!)$, and $\sum c_a/a=0$, so the
terms $n\log n-n$ cancel and $C(n)\le1.23n+6(1+\log n)$. With
$\log(UV)>9.79n-0.4$, Lemma 3 then fails for every $n\ge49{,}152$
(Proposition 4). No estimate for the primes enters.

*The certificate* (Section 5, pp. 6--7). An integer $a^2+1$ has no positive
divisor $d\equiv3\pmod4$; the paper argues this by a descent. So an index
$i$ with a $d\equiv3\pmod4$ and a $t$ such that $(i!+1)t^2+1\equiv0\pmod d$
cannot have $i!+1$ a square. The paper prints a Python program that finds
such witnesses for every $i<49{,}152$ other than $4$, $5$ and $7$, with $18$
moduli from $49{,}171$ to $49{,}523$, and reports how many indices each
excludes. Uniqueness of the nonnegative square root gives the pairs.

*In Lean.* Section 6 (p. 8) says that the theorem is `Brocard.pairs` and its
set form `Brocard.indices` in Berish's Lean development, whose
[[factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/brocard_indices|result page]]
quotes both statements; there the certificate is checked by the kernel in
$64$ blocks of $768$ indices.

*Version 1.* Under its hypothesis, version 1 averages the two orderings of
$U$ and $-V$, bounds the loss with a Chebyshev estimate
$.90x\le\psi(x)\le1.11x$ for $x\ge2{,}500{,}000$ (its Lemma 2) to get
$n<10^7$, and excludes the smaller $n$ by quadratic residues modulo the $25$
numbers $10^7+d$ that it lists.

## Dependencies

[[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/proposition_2|Proposition 2]],
and through it the height inequality of OpenAI's Lean development for Beal's
conjecture
([[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|cyclic_global]]),
which is unrefereed. Lemma 3 and Proposition 4 of the note, which have no
pages here, and the elementary bounds on $\log2$ and $\log3$ it derives
from a series. The finite computation of Section 5, which the note reports
and which was not rerun here.

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: the
  theorem is the problem's statement with the answer yes. Version 1 states
  it under an assumed inequality; version 2 states it from OpenAI's Lean
  development.
