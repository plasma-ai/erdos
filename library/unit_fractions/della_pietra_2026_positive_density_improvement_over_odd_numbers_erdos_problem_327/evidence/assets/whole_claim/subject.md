# Problem 327

Frozen on 22 December 2026 at 04:33:26 UTC. The contract is
`docs/verification.md` as read on that day. No native L-claims
are required. The supplied programs were for reading only.

## wiki/problems/unit_fractions/E0327/_index.md

**Statement.** Suppose $A\subseteq \{1,\ldots,N\}$ is such that if $a,b\in A$
and $a\neq b$ then $a+b\nmid ab$. Can $A$ be 'substantially more' than the odd
numbers?

What if $a,b\in A$ with $a\neq b$ implies $a+b\nmid 2ab$? Must $\lvert
A\rvert=o(N)$?

## wiki/problems/unit_fractions/E0327/claims/2026_07_29_della_pietra.md

**Claim.** Theorem 1.1 of Donald Della Pietra's manuscript, *A
positive-density improvement over the odd numbers in Erdős Problem 327*
(version 1 of 29 July 2026, 14 pages, the release PDF linked above; the
revised version of 30 July 2026, 15 pages, at the repository head linked
above; Theorem 1.1 is on p. 1 of both): there are absolute constants
$\varepsilon>0$ and $N_0$ such that for every $N\ge N_0$ some
$A\subseteq\{1,\ldots,N\}$ has $|A|\ge(\frac12+\varepsilon)N$ and
$a+b\nmid ab$ for all distinct $a,b\in A$. In the notation of
[[problems/unit_fractions/E0327/_index|Problem 327]], $f_1(N)\ge(\frac12+\varepsilon)N$
for large $N$, a positive answer to the first question: such a set can
exceed the odd numbers by a positive proportion of $N$. The claimant's notes
add that the manuscript also proves, independently of
[[problems/unit_fractions/E0327/claims/2026_07_16_sawin|Sawin's preprint]],
that sets with $a+b\nmid2ab$ for all distinct members can have positive
density, the negative answer to the second question.

## Written subject

[Fixed manuscript](https://github.com/donalddellapietra/erdos-327-proof/blob/a7201442f71af90a8e7b930f993c8eec69f685cf/erdos-327-positive-density-della-pietra.pdf)

Donald Della Pietra, 30 July 2026 revision. Use 327.pdf pp. 1–13
through the proof of Theorem 1.1, the mathematical errata on p. 14
and references on p. 15. Both questions are assigned. Include §4.3
for the second question, with the quantifier over every sufficiently
large N. The 29 July release and the variants paper are outside scope.
The inert 327.py.txt is paper/supplement/verify_certificate.py and
327-cert.py.txt is its target controls/verify_two_endpoint_anatomy.py
at the same revision. Establish the strict parameter inequalities
independently. No execution evidence is supplied.

The second target from the start of p. 2 is “there is an absolute
$c>0$ such that $f_2(N)\ge cN$ for every sufficiently large $N$”.

## Analytic inputs

- breteche.pdf is de la Bretèche and Tenenbaum, arXiv:2403.19320v6
  (4 August 2025), pp. 1–5. Use §2 and Theorem 3.1 of §3. Include
  the passage to the particular boxes, forms, weight class, uniform
  constants, coprimality restrictions and local factors in the subject.
- Here is a direct deduction to check for Proposition 2.1 in place of the
  book citation. Take the two hypothesis bounds to be $C_1,C_2$ as
  in the one-variable estimate. For $Y\ge2$, put
  $H=\sum_{m\le Y}g(m)/m$. Splitting $\log Y=\log n+\log(Y/n)$
  in the sum over $n\le Y$ costs at most $YH$ for the second term.
  For the first, use exact prime-power divisors $p^\nu\Vert n$ and
  $n=p^\nu m$, then discard the coprimality constraint after factoring.
  This gives an upper bound
  $$\sum_{m\le Y}g(m)\sum_{p^\nu\le Y/m}g(p^\nu)\log(p^\nu)
  \le(C_1+C_2)YH.$$
  Indeed, the higher powers cost at most $C_2Y/m$ in the inner sum.
  Bound $H$ by the product of $1+\sum_{\nu\ge1}g(p^\nu)/p^\nu$
  over $p\le Y$. Mertens' product theorem gives
  $1/\log Y\ll\prod_{p\le Y}(1-1/p)$, and
  $(1-1/p)(1+s)\le1-1/p+s$ for $s\ge0$. For $1\le Y<2$
  the claim follows directly. The standard Mertens estimates used
  elsewhere are $\sum_{p\le x}1/p=\log\log x+O(1)$ and
  $\prod_{p\le x}(1-1/p)\asymp1/\log x$ for $x\ge2$.
