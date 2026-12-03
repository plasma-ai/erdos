---
name: primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii
title: "Schoenfeld: Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II"
desc: |
  Explicit bounds for the Chebyshev functions and, under the Riemann
  hypothesis, Corollary 1 (p. 339): |pi(x) - li(x)| < sqrt(x) log x/(8 pi)
  for every x >= 2657, the explicit form of von Koch's bound, read at the
  print.
license: reserved
created: 2026-11-25T11:40:54Z
updated: 2026-11-25T17:17:52Z
---

# Schoenfeld: Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II

[[primes/_index|..]]

[[primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1|corollary_1]]: If the Riemann hypothesis holds, then |pi(x) - li(x)| < sqrt(x) log x/(8 pi)
for every x >= 2657, and pi(x) - li(x) < sqrt(x) log x/(8 pi) for every
x >= 3/2: the explicit form of von Koch's bound, read at the print.

***

Lowell Schoenfeld, "Sharper bounds for the Chebyshev functions $\theta(x)$ and
$\psi(x)$. II," Math. Comp. 30 (1976), no. 134, 337--360,
doi:10.1090/S0025-5718-1976-0457374-X, MR0457374; corrigendum, Math. Comp. 30
(1976), no. 136, 900. The volume, pages, DOI and corrigendum are those of the
publisher's page for the paper,
https://www.ams.org/journals/mcom/1976-30-134/S0025-5718-1976-0457374-X/,
which prints "© Copyright 1976 American Mathematical Society" (read
2026-11-25), every other right reserved.

The copy read for this card is the publisher's PDF as the Internet Archive
archived it on 31 January 2026,
http://web.archive.org/web/20260131234622/https://www.ams.org/journals/mcom/1976-30-134/S0025-5718-1976-0457374-X/S0025-5718-1976-0457374-X.pdf,
whose first page, p. 337, prints "Copyright © 1976, American Mathematical
Society". The corrigendum was read in the publisher's PDF of the Corrigenda
page as the Internet Archive archived it on 15 June 2025,
http://web.archive.org/web/20250615014300/https://www.ams.org/journals/mcom/1976-30-136/S0025-5718-1976-0457375-1/S0025-5718-1976-0457375-1.pdf.

## Overview

The abstract (p. 337) says that the paper strengthens the bounds of its first
part, shows that the interval $(x,x+x/16597)$ contains a prime for every
$x\ge2{,}010{,}760$, and gives explicit bounds for the Chebyshev functions
under the Riemann hypothesis. The paper uses the references and continues the
paragraph numbering of that first part, Rosser and Schoenfeld's "Sharper
bounds for the Chebyshev functions $\theta(x)$ and $\psi(x)$", Math. Comp. 29
(1975), 243--269, its reference [11], and keeps its notation except for
$T_1$, as its Section 8 notes (p. 337); it defines neither $\pi(x)$ nor
$\operatorname{li}(x)$ itself. That first part is not held, and its
definitions were not read here.

The corpus consumes one statement of the paper, Corollary 1 of its Section 6,
"Estimates under the Riemann Hypothesis" (p. 339). It reads "If the Riemann
hypothesis holds, then", followed by the two displays

$$
|\pi(x)-\operatorname{li}(x)|<\frac{\sqrt x\log x}{8\pi}
\qquad\text{if }2{,}657\le x,
\tag{6.18}
$$

$$
\pi(x)-\operatorname{li}(x)<\frac{\sqrt x\log x}{8\pi}
\qquad\text{if }3/2\le x.
\tag{6.19}
$$

Section 6 opens (p. 337) by saying that its result is of the strength of von
Koch's estimate (Acta Math. 24 (1901), 159--182, the paper's reference [7]),
which had an unspecified constant where Schoenfeld has $1/(8\pi)$; von Koch's
theorem is that the Riemann hypothesis gives
$\pi(x)=\operatorname{li}(x)+O(\sqrt x\log x)$.

Two papers on the library's cards restate (6.18), and a third states it.
[[primes/axler_2018_new_estimates_some_functions_defined_over_primes/_index|Axler's
refereed paper of 2018]] restates it as its display (3.4), citing "[33,
Corollary 1]", and calls it an explicit version of von Koch's theorem.
[[primes/chahal_et_al_2025_second_hardy_littlewood_conjecture/_index|Chahal
et al.'s preprint]] restates it as its display (1.8), citing the paper without
a label. Both have $<$ and $x\ge2657$, as the print has; they define
$\operatorname{li}$ with different lower limits, as the result page records.
Büthe's paper on partial RH assumptions (arXiv:1410.7015v4, introduction)
calls the bound, with $\le$ for $x>2657$, "the well-known Schoenfeld bound"
implied by the Riemann hypothesis. The Riemann hypothesis is a theorem
([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]), so the bound holds unconditionally,
in the form Schoenfeld proved it.

**Read status.** Claims checked: Corollary 1, both displays and its
hypothesis, was read clause by clause on the page image of p. 339 of the
archived copy named above; its proof (pp. 339--340) was read on the page
images for its structure and not checked. The paper's other results are not
consumed. The corrigendum corrects (7.4) of Theorem 11 on p. 342 and a line
on p. 349, and nothing on pp. 337--340, where Theorem 10, Corollary 1 and
their proofs stand.

**Results.**
[[primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1|Corollary 1]]
(p. 339): under the Riemann hypothesis,
$|\pi(x)-\operatorname{li}(x)|<\frac1{8\pi}\sqrt x\log x$ for $x\ge2657$, and
$\pi(x)-\operatorname{li}(x)<\frac1{8\pi}\sqrt x\log x$ for $x\ge3/2$.

**Bears on.**

- [[../wiki/problems/primes/E0950/_index|#950]]: the corollary counts the
  primes in the backward intervals below $n$ that the summation-by-parts
  identity linked from the page weighs, with error $O(\sqrt n\log n)$; the
  shortest intervals, which carry the largest weights, are not reached.
- [[../wiki/problems/primes/E1184/_index|#1184]]: the corollary counts the
  primes in the intervals $(n/a,(n+k)/a]$ of the page's decomposition, with
  errors whose sum over the cofactors is $o(k)$ when $\alpha<3/2$.
- [[../wiki/problems/factorials_binomials/E0685/_index|#685]]: through the
  reduction of Tao's and shoonya's posts in the problem's thread, the same
  counts give the prime factors of $\binom nk$ above $k$, with errors whose
  sum is $o(k)$ when $k\ge n^{2/3+\epsilon}$.

None of these decides its problem; the corollary's page states each use.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
