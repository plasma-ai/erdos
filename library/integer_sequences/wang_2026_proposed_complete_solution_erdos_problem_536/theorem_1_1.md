---
name: integer_sequences/wang_2026_proposed_complete_solution_erdos_problem_536/theorem_1_1
title: "Theorem 1.1: f(N) = o(N) for sets with no three distinct elements of equal pairwise least common multiples"
desc: |
  Wang's density theorem and pair-product lemma. Every set of positive
  upper natural density contains three distinct integers with equal
  pairwise least common multiples.
created: 2026-09-18T06:20:00Z
updated: 2026-12-22T05:02:36Z
---

***

## Statement

A set of positive integers is called safe when no three distinct members
$a,b,c$ of it satisfy

$$
\operatorname{lcm}(a,b)=\operatorname{lcm}(a,c)=\operatorname{lcm}(b,c),\qquad(1.1)
$$

and $f(N)$ is the size of a largest safe subset of $\{1,\ldots,N\}$ (p. 1).
**Theorem 1.1.** As $N\to\infty$, $f(N)=o(N)$.

**Lemma 2.1** (pair-product form, p. 2). For three distinct positive
integers $a,b,c$, (1.1) holds exactly when, in some order, they can be
written as

$$
a=txy,\qquad b=txz,\qquad c=tyz\qquad(2.1)
$$

with $t,x,y,z$ positive integers and $x,y,z$ pairwise coprime.

The proof (p. 2) compares valuations: with $L$ the common value in (1.1)
and $A,B,C,M$ the exponents of a prime $p$ in $a,b,c,L$, at least two of
$A,B,C$ equal $M$; putting $x=L/c$, $y=L/b$, $z=L/a$ and $t=abc/L^2$ gives
(2.1). For squarefree integers the lemma says that equal pairwise least
common multiples are three prime supports with equal pairwise unions, "the
bridge between the integer problem and the set systems used below".

**Standing.** Plasma AI accepted the written proof of the
[[../wiki/problems/integer_sequences/E0536/claims/2026_07_14_wang|density claim]].
The manuscript is hosted on GitHub and was submitted to the
erdosproblems.com proof-claim tab on 14 July 2026. The tab labels it
a partial proof claim. The order of growth of $f(N)$ remains open. The
tab's submission declares that the claim was produced using an AI model (GPT-5.6
Sol); the manuscript carries no statement about AI use, and its title page gives
the author's affiliations as Columbia University and Multiscalar Intelligence.

**Source.** S. Wang, *A Proposed Complete Solution to Erdős Problem 536*,
manuscript, 33 pages. The
[[integer_sequences/wang_2026_proposed_complete_solution_erdos_problem_536/_index|source card]]
identifies the 22 July text at the revision of 2 August 2026.
Theorem 1.1 and the proof strategy are on p. 1, Lemma 2.1 on p. 2,
Propositions 2.2 and 2.3 on p. 3, Proposition 3.1 on pp. 3–4 and the
completion of the proof on p. 32. Appendix A and the references are on
pp. 32–33. These passages were read in the text layer, pp. 1–4 and 32
also on the page images (the text layer garbles the factor $3^H$ in
(2.6)). The finite-prime envelope is Proposition 3.1 in this version.
An erdosproblems.com comment of 7 September 2026 cites it as Proposition
2.5. The repository holds the source `paper.tex`, not read.

**Read depth.** Proof verified for Theorem 1.1, including Lemma 2.1,
the reductions in §3, the common cutoff in §4, the two moment estimates
and their use in §§7–8. The
[[../wiki/problems/integer_sequences/E0536/claims/evidence/verify/whole_claim/report|independent review]]
and
[[../wiki/problems/integer_sequences/E0536/claims/evidence/verify/whole_claim/grade|grade]]
cover pp. 1–33. They check the finite comparisons directly, including
the mark counts for arbitrary lengths and the strict exponent
inequalities. The companion verifier was read as text only. The
review does not certify execution or the Lean development.

## Proof pointer

The manuscript's own outline (pp. 1--2, display (1.2)): "positive density
$\Rightarrow$ a finite-prime envelope $\Rightarrow$ a squarefree
moving-prefix capacity $\Rightarrow$ balanced pair-product cubes
$\Rightarrow$ a cap-set saving", the first two arrows deterministic.
Section 2 records the pair-product form and the external inputs
(Proposition 2.2, prime-number estimates and the Brun–Titchmarsh bound
$\pi(x+h)-\pi(x)\le2h/\log h$ for $2\le h\le x$; Proposition 2.3, the
Ellenberg–Gijswijt bound $|A|\le3\kappa_{\mathrm{cap}}^H3^H$ for line-free
$A\subseteq\mathbb F_3^H$ with $\kappa_{\mathrm{cap}}=(7/12)2^{2/3}<1$).
Section 3 proves the finite-prime envelope (Proposition 3.1): for a finite
set $P$ of primes, with $b_P(T)$ the size of a largest safe subset of the
$P$-smooth integers up to $T$ and $\delta_P=\prod_{p\in P}(1-1/p)$,

$$
\limsup_{N\to\infty}\frac{f(N)}N\le C(P):=\delta_P\int_1^\infty b_P(T)\,\frac{dT}{T^2},
$$

by splitting $n=mq$ with $q$ $P$-smooth and $m$ coprime to $P$ and noting
that a safe set restricted to one $m$-fiber is safe (this is the elementary
reduction that the erdosproblems.com thread also uses); it then deletes prime
exponents equal to one and reduces to a normalized squarefree capacity.
Section 4 proves a transference principle from balanced pair-product
cubes to a cap-set saving; Sections 5 and 6 build one prime-band
coordinate with a five-state coupling and prove the first-moment lower
bound $\mathbb P(B_T)\gg w^2$ and the second-moment upper bound
$\mathbb E[\mathbb P(B_T\mid S)^2]\ll w^4$; Section 7 brings every word
marginal close in $L^1$ to the ambient product law by choosing each cube
coordinate's active band at random among many alternatives (Proposition
7.1); Section 8 places the bands,
verifies the hypotheses of its Corollary 3.3 and concludes $f(N)=o(N)$
(p. 32). Appendix A describes a companion exact-arithmetic Python verifier
for the finite algebraic and combinatorial checks (not run here).

The profile in §6 is needed even when both colorings put all their
marks on one line. For $\lambda=(1-\vartheta)\log T$ it forces at least
$a\lambda$ primes in the common root, where $a=23/25$ and
$\vartheta=1/200$. The rank-one contribution gains a factor
$3^{-a\lambda}=o(w)$ since $a(1-\vartheta)\log3>1$ and
$w=\eta/T$ with $\eta\to0$ and $\log(1/\eta)=o(\log T)$ as in (5.5).
The first pivot gives the other factor of order $w$. The proof of
Corollary 6.5 uses $X_h$ on p. 27 for a missing set of primes and
on p. 28 for the sum of their weights. The interval condition is on
the sum.

The application of Proposition 7.1 uses disjoint bands across all
groups. Sampling on different bands within a group is independent
conditional on its active index. On p. 31 the ambient law is the
reference product measure. Equation (7.5) gives the actual density
relative to it by averaging over the $M$ possible active bands.
With $K$ from (6.35), the review bounds the normalized squarefree
capacity in (8.7) by

$$
3\kappa_{\rm cap}^{H}+\tfrac12H\sqrt{K/M}
+\tfrac{11}{2}H\eta_y,\qquad \eta_y=1/\log\log y.
$$

Choose $H$ first, then $M$, then take $y$ sufficiently large.
For each such fixed $y$, Propositions 3.1 and 3.2 bound the limsup
of $f(N)/N$ by this expression plus $\sum_{n>\log y}n^{-2}$. The
tail tends to zero, giving the conclusion of Corollary 3.3.

## Dependencies

The
[[../wiki/problems/integer_sequences/E0536/claims/evidence/verify/whole_claim/_index|reading record]]
identifies the editions used for the two propositions on p. 3.

- Proposition 2.2. The review derives (2.2)–(2.4) by partial summation
  from [Johnston and Yang](https://arxiv.org/pdf/2204.01980v2),
  Corollary 1.3, (1.6), pp. 1–2. For (2.5) it checks the statement
  of Montgomery and Vaughan with modulus one and constant two in
  [Yamada](https://arxiv.org/pdf/2312.16090v1), p. 1, (1) and the
  attribution after (2). These are statement checks only. The local
  upper bound of Lemma 5.1 also follows from (2.2) with endpoint
  atoms included.
- Proposition 2.3. The review verifies the required specialization of
  [Ellenberg and Gijswijt](https://arxiv.org/pdf/1605.09223v1),
  Theorem 4, pp. 1–3. All three coefficients are one over
  $\mathbb F_3$. Taking $t=1/2$ in the monomial bound gives
  $\kappa_{\rm cap}^3=343/432<1$.

## Bears on

- For [[../wiki/problems/integer_sequences/E0536/_index|Problem 536]],
  Theorem 1.1 answers the density question. A set avoiding the triple
  has at most $f(N)$ members up to $N$, so its upper natural density
  is zero. Lemma 2.1 is the normal form of an lcm triangle used throughout
  the erdosproblems.com thread, and Proposition 3.1 is the reduction behind the
  thread's computer-assisted upper bounds of 2026.
