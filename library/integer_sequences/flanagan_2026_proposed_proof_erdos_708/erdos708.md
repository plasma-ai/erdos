---
name: integer_sequences/flanagan_2026_proposed_proof_erdos_708/erdos708
title: Flanagan's uniform bound for positive intervals
desc: |
  States the bound of two selections per input for every positive interval,
  using four estimates for primes as an explicit Lean hypothesis.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

For integers $M\ge1$, $K\ge0$ and $A\subseteq\{1,\ldots,M\}$, Flanagan
claims that there exists $B\subseteq\{K+1,\ldots,K+M\}$ with
$|B|\le2|A|$ and $\prod_{a\in A}a\mid\prod_{b\in B}b$.

**Source.**
[[integer_sequences/flanagan_2026_proposed_proof_erdos_708/_index|Flanagan]],
[revision 1](https://github.com/mfflanag1/erdos-708/tree/67c87baa52d138f4d74a90188435cb289fb00c2b),
`Erdos-708-exact.pdf`, p. 1, and `lean/Erdos708/L6Main.lean`,
`Erdos708.erdos708`. The Lean theorem also allows $M=0$.

**Hypothesis in Lean.** `RSHyp` in `L6Basic.lean`, line 309, asks for
the following inequalities, where $\pi(x)$ counts primes up to $x$,
$H(x)=\sum_{p\le x}1/p$ over primes, $L=\log x$ and the same constant
$B_0\in\mathbb R$ works in both estimates for $H$:

$$
\begin{aligned}
\pi(x)&<(x/L)(1+3/(2L)) &&(x>1),\\
\pi(x)&>x/L &&(x\ge17),\\
H(x)&>\log L+B_0-1/(2L^2) &&(x>1),\\
H(x)&<\log L+B_0+1/(2L^2) &&(x\ge286).
\end{aligned}
$$

The Lean README identifies these with Rosser and Schoenfeld (1962),
pp. 69–70, (3.2), (3.5), (3.17) and (3.18).

**Proof pointer.** `lemma6_of_RS` uses induction on the interval length,
finite estimates and the prime bounds for the tail. `erdos708_of_lemma6`
uses the resulting comparison to pay for rounding a fractional cover.
The README reports four compiler-dependent `native_decide` computations,
covering two ranges of interval lengths and two finite sums over primes.

**Read status.** Claims checked in the print and Lean, including the
formal hypothesis. The attribution of the prime bounds was read in the
README and the outside review. No comparison with the 1962 paper or proof
verification was made here.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], both bounds
  by taking $M=\max A$ and using the sign reduction.
