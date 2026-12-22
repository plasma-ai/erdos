# Written mathematical subject for Problem 486

Frozen 2026-12-22T03:25:06Z.

## Problem

Source `wiki/problems/divisors/E0486/_index.md`, lines 27–40

**Statement.** Let $A\subseteq \mathbb{N}$, and for each $n\in A$ choose some
$X_n\subseteq \mathbb{Z}/n\mathbb{Z}$. Let

$$
B = \{ m\in \mathbb{N} : m\not\in X_n\pmod{n}\textrm{ for all }n\in A\textrm{ with }m>n\}.
$$

Must $B$ have a logarithmic density, i.e. is it true that

$$
\lim_{x\to \infty} \frac{1}{\log x}\sum_{\substack{m\in B\\ m<x}}\frac{1}{m}
$$

exists?

## Claim and scope

Source `wiki/problems/divisors/E0486/claims/2026_07_16_wang.md`, lines 39–54 (excerpt)

**Claim.** The answer to [[problems/divisors/E0486/_index|Problem 486]] is
no. Theorem 1.1 of S. Wang, *A Proposed Solution to Erdős Problem 486* (10
pages, hosted in the author's GitHub repository; first posted on 16 July 2026,
last changed on 22 July 2026, and linked above at the repository's commit of
2 August 2026) asserts that there are a fixed infinite $A\subseteq\mathbb N$
and fixed $X_n\subseteq\mathbb Z/n\mathbb Z$ for $n\in A$ such that the
survivor set $B$ of the statement satisfies

$$
\liminf_{x\to\infty}\frac1{\log x}\sum_{\substack{m<x\\m\in B}}\frac1m
\leq\frac{177}{200}
<\frac{49}{50}
\leq\limsup_{x\to\infty}\frac1{\log x}\sum_{\substack{m<x\\m\in B}}\frac1m,
$$

so that $B$ has no logarithmic density.

Source `wiki/problems/divisors/E0486/claims/2026_07_16_wang.md`, lines 86–94 (excerpt)

Remark 1.2 observes that replacing the strict
activation $n<m$ by $n\leq m$ changes $B$ by a primitive set, which by
Behrend's theorem has logarithmic density zero. The manuscript places the
construction outside the summable regime $\sum_{n\in A}|X_n|/n<\infty$ of
Araújo's positive theorem, since every installed scale contributes a fixed
positive amount to that sum (Section 1, Remark 4.1). With many residues per
modulus, the construction also lies outside the zero-residue case $X_n=\{0\}$
of Davenport and Erdős, recorded on its own
[[problems/divisors/E0486/claims/1936_01_01_davenport_erdos|claim page]].

## Mathematical statement from the source record

Source `library/integer_sequences/wang_2026_proposed_solution_erdos_problem_486/_index.md`, lines 33–46

Wang studies the delayed multi-residue sieve obtained from an arbitrary set of
moduli $A\subseteq\mathbb N$ and subsets $X_n\subseteq\mathbb Z/n\mathbb Z$:

$$
B(A,X)=\{m\in\mathbb N:m\bmod n\notin X_n\text{ for every }n\in A\text{ with }n<m\}.
$$

This is equation (1.1) in Section 1. The question is whether
$L_B(x)=(\log x)^{-1}\sum_{m<x,\,m\in B}m^{-1}$ must converge. Theorem 1.1 gives
a negative answer: there are fixed infinite $A$ and fixed sets $X_n$ for which

$$
\liminf_{x\to\infty}L_B(x)\le 177/200<49/50\le\limsup_{x\to\infty}L_B(x).
$$

## Full proof

Shouqiao Wang, *A Proposed Solution to Erdős Problem 486*, 22 July 2026,
[paper.pdf](https://github.com/ShouqiaoW/erdos/blob/d28713ac8245ca86a686b8c67370a8d19d81b242/486/paper.pdf).
The following names identify the supplied copies.

- `proof.pdf` is the complete paper, pp. 1–10, identical to
  `library/integer_sequences/wang_2026_proposed_solution_erdos_problem_486/wang_2026_proposed_solution_erdos_problem_486.pdf`.
- `proof.md` is the reading text of Sections 1–5 and references,
  lines 23–587 of `library/integer_sequences/wang_2026_proposed_solution_erdos_problem_486/wang_2026_proposed_solution_erdos_problem_486.md`.
  The page images of the PDF govern if the texts differ.

Theorem 1.1, including both quantitative bounds, is on p. 1. The definition
uses positive integers and natural logarithms, with real cutoff $x$.
Remark 1.2 on pp. 1–2 discusses inclusive activation. Remark 4.1 on p. 8
addresses summability. Section 5 discusses the singleton case separately.
No native L-claim is a premise. There is no program, table of computed
inputs or computational certificate in the written proof.

## External statements for the proof

1. Bertrand's postulate, cited as Hardy and Wright [9]. The statement is
   supplied independently in [Bertrand's Postulate](https://math.stanford.edu/~ksound/Math155W10/Bertrand.pdf),
   Stanford Math 155, p. 1, accessed 2026-12-22.
   For every integer $n$ at least 2, a prime $p$ exists with $n<p<2n$.
2. Bounded differences, McDiarmid [11]. Lutz Warnke,
   [On the method of typical bounded differences](https://arxiv.org/abs/1212.5796v1),
   p. 2, Theorem 1, including the preceding
   lower-tail statement and formulas (1) and (2). The hypothesis is a
   function of independent inputs whose variation when changing coordinate
   $i$ alone is at most $c_i$. Each one-sided deviation from its mean by
   at least $t$ has probability at most
   $\exp(-2t^2/\sum_i c_i^2)$ for $t\ge 0$ and positive denominator.
3. Wassily Hoeffding [10],
   [Probability inequalities for sums of bounded random variables](https://doi.org/10.1080/01621459.1963.10500830),
   JASA **58** (1963), 13–30. The [scan](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf)
   supplies p. 13, (1.1)–(1.2) and
   p. 15, Theorem 1 through (2.3).
   With independent $X_i\in[0,1]$, average $\bar X$, $\mu=E\bar X$,
   and $0<t<1-\mu$, the probability that $\bar X-\mu\ge t$ is
   at most $\exp(-2nt^2)$.

Other standard background in the text includes normalized Haar probability
on the profinite integers, the Chinese remainder theorem, harmonic sums,
Chebyshev's and Markov's inequalities, Tonelli's theorem and the union bound.

## Statements for the remarks and comparisons

- Behrend [3], [On sequences of numbers not divisible one by another](https://doi.org/10.1112/jlms/s1-10.37.42),
  J. London Math. Soc. **10** (1935), 42–44. The independent statement
  supplied is [Alexeev et al.](https://arxiv.org/abs/2605.00301v1),
  p. 4, Theorem 1.5 and (1.3), which attributes
  (1.3) to Behrend. A primitive set consists of positive integers with no
  two distinct members dividing one another. For such a set $A$,
  $\sum_{n\in A\cap[1,x]}1/n\ll\log x/\sqrt{\log\log x}$ for $x\ge 3$.
- Francisco Araújo [1], [Sarnak's program for Erdős sieves. Part I](https://arxiv.org/abs/2602.24031v1),
  p. 26, Theorem 3.25. The image gives the
  printed notation, summability hypothesis and density conclusion.
- Davenport and Erdős [5], [On sequences of positive integers](https://doi.org/10.4064/aa-2-1-147-151),
  Acta Arith. **2** (1936), pp. 147–151, Theorem 1(a), p. 149. The
  following excerpt gives the statement with the notation of [6],
  their [1951 paper](https://doi.org/10.18311/JIMS/1951/17063).

Source `library/divisors/davenport_1951_sequences_positive_integers/main_theorem.md`, lines 28–50

*Setting (p. 19).* Let $a_1,a_2,\ldots$ be an infinite sequence of distinct
natural numbers, arranged in increasing order, and let $b_1,b_2,\ldots$ be the
sequence of all numbers divisible by at least one $a_j$. For each $m$, let
$A(a_1,\ldots,a_m)$ be the density of the numbers divisible by at least one of
$a_1,\ldots,a_m$; equation (1) expresses it by inclusion–exclusion over least
common multiples. It does not decrease as $m$ grows, and equation (2) sets

$$
A=\lim_{m\to\infty}A(a_1,a_2,\ldots,a_m).
$$

*Logarithmic density (p. 20).* With
$\beta(x)=\sum_{b_i\leq x}1/b_i$ (equation (3)), the logarithmic density of the
$b$ sequence is $\lim_{x\to\infty}\beta(x)/\log x$ when the limit exists.

**Main theorem** (p. 20, proved pp. 20–23). For every such sequence,

- the lower (natural) density of the $b$ sequence equals $A$; and
- the $b$ sequence has a logarithmic density, and it equals $A$:

$$
\lim_{x\to\infty}\frac{1}{\log x}\sum_{b_i\leq x}\frac{1}{b_i}=A.
$$
