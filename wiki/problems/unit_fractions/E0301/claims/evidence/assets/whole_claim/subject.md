# Problem 301

Frozen on 22 December 2026 at 04:33:26 UTC. The contract was
`docs/verification.md`. The Statement and Claim follow as supplied
to both readers. No native claim is a premise.

## wiki/problems/unit_fractions/E0301/_index.md

**Statement.** Let $f(N)$ be the size of the largest $A\subseteq \{1,\ldots,N\}$
such that there are no solutions to

$$
\frac{1}{a}= \frac{1}{b_1}+\cdots+\frac{1}{b_k}
$$

with distinct $a,b_1,\ldots,b_k\in A$?

Estimate $f(N)$. In particular, is it true that $f(N)=(\tfrac{1}{2}+o(1))N$?

## wiki/problems/unit_fractions/E0301/claims/2026_07_30_della_pietra.md

**Claim.** Let $f(N)$ be the extremal function of
[[problems/unit_fractions/E0301/_index|Problem 301]]. The manuscript *A
positive-density improvement for all-length unit-fraction-free sets*
(Theorem 1.1, p. 1) states that there is an absolute $\varepsilon>0$ such
that $f(N)\ge(1/2+\varepsilon)N$ for all sufficiently large $N$. If correct,
this answers the problem's particular question, whether
$f(N)=(1/2+o(1))N$, in the negative; the monograph's question of 1980,
whether the interval example $(N/2,N]$ can be beaten by a positive
proportion, would be answered yes. The claim's own account of the route: a
set inside $(N/3,N]$ admits no relation with three or more terms, since a
$k$-term relation forces $ak<N$; the construction keeps a centered-regular
subset of the top half $[\lceil N/2\rceil,N]$ and adjoins the centered-regular
odd integers of $(N/3,N/2)$ free of prime factors below a parameter $L$, so
that any surviving two-term relation $1/a=1/b+1/c$ has both $b$ and $c$ even
and can be written $a=trs$, $b=tr(r+s)$, $c=ts(r+s)$; Theorem 3.1 of de la
Bretèche and Tenenbaum, a mean-value bound for arithmetic functions at the
three linear forms $r$, $s$, $r+s$, together with Tenenbaum's one-variable
mean-value theorem for multiplicative functions, show that the elements
involved in such relations number far fewer than the $\asymp N\rho_L$
adjoined ones, $\rho_L=\prod_{p<L}(1-1/p)$, and deleting them leaves a
relation-free set of size at least $N/2+N\rho_L/24$.

## Written subject

Donald Della Pietra, *A positive-density improvement for all-length
unit-fraction-free sets*, [draft of 30 July 2026](https://github.com/donalddellapietra/erdos-301-proof/blob/789c6f045dbc81da3811031247d186a7128dafce/erdos-301-positive-density-della-pietra.pdf).
The extract called `301.pdf` included pp. 1–8 and the references on
original p. 10. It covered the whole written argument for Theorem 1.1
and both consequences for the half interval. The general estimate,
the separate upper bound, §8 and finite experiments were excluded.

- Page 1 defines the forbidden relation in (1) and gives Theorem 1.1.
  The estimate and regularity condition (2) are on p. 2. Lemmas 2.2
  and 2.3 on pp. 3–4 control exceptions and a residual sum.
- Lemmas 3.1 and 3.2 on p. 4 reduce all lengths to length two and
  give the exact coordinates (7). Proposition 4.1 on pp. 5–6 gives
  (9) for the three linear forms. Proposition 5.1 on pp. 6–7 bounds
  the number of triples.
- Equation (22) and Table 1 on p. 7 specify seven rational parameters
  and five strict comparisons. Section 7 on p. 8 fixes the parameters
  before taking $N$ large and deletes just the heads of conflicts.

The inert text `301.py.txt` was the
[author's control](https://github.com/donalddellapietra/erdos-301-proof/blob/789c6f045dbc81da3811031247d186a7128dafce/controls/verify-rough-third-excess.py)
at the same revision. Its `log_bounds` and `parameter_checks`
functions give the series, parameters and inequalities. The assignment
required independent checks of the strict inequalities. No execution
of this control or sample output is part of the proof.

## Analytic inputs

The supplied `breteche.pdf` comprised pp. 1–5 of R. de la Bretèche
and G. Tenenbaum, *Mean values of arithmetic functions and application
to sums of powers*, [arXiv:2403.19320v6](https://arxiv.org/abs/2403.19320v6),
4 August 2025. Section 2 and Theorem 3.1 of §3 on pp. 3–4 give the
weight class, box restrictions, constants, coprimality tests and local
factors. The proof uses the specialization to $R,S,R+S$. Compare
(3·3) with (4·4) on p. 5.

The supplied direct deduction in place of the book citation for
Proposition 2.1 follows.

Take the two hypothesis bounds to be $C_1,C_2$ as
in the one-variable estimate. For $Y\ge2$, put
$H=\sum_{m\le Y}g(m)/m$. Splitting $\log Y=\log n+\log(Y/n)$
in the sum over $n\le Y$ costs at most $YH$ for the second term.
For the first, use exact prime-power divisors $p^\nu\Vert n$ and
$n=p^\nu m$, then discard the coprimality constraint after factoring.
This gives an upper bound

$$
\sum_{m\le Y}g(m)\sum_{p^\nu\le Y/m}g(p^\nu)\log(p^\nu)
\le(C_1+C_2)YH.
$$

Indeed, the higher powers cost at most $C_2Y/m$ in the inner sum.
Bound $H$ by the product of $1+\sum_{\nu\ge1}g(p^\nu)/p^\nu$
over $p\le Y$. Mertens' product theorem gives
$1/\log Y\ll\prod_{p\le Y}(1-1/p)$, and
$(1-1/p)(1+s)\le1-1/p+s$ for $s\ge0$. For $1\le Y<2$
the claim follows directly. The standard Mertens estimates used
elsewhere are $\sum_{p\le x}1/p=\log\log x+O(1)$ and
$\prod_{p\le x}(1-1/p)\asymp1/\log x$ for $x\ge2$.
