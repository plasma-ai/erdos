---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_840
title: Davis's sharp coefficient for quasi-Sidon sets
desc: |
  Davis proves the optimal quasi-Sidon coefficient is $\sqrt{2/C}$, where
  $C$ is the infimum of the convolution peaks of probability densities on
  the unit interval.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.** Cinna Davis, *Sharp asymptotics for the Erdős–Freud sumset
problems*, 11 December 2026,
[original note](https://github.com/1337isnot1337/solved-conjectures/tree/a86ffb2afdd3490c3ea73829e9b96f75854173a8/research/erdos-819-quasi-sidon/sharp),
“The results”, in the
[[additive_combinatorics/davis_2026_solved_conjectures/_index|collection]].
The
[online edition](https://itsdavis.com/solved-conjectures/results/erdos-819-quasi-sidon/sharp/)
also credits Jamar Johnson with the upper estimate. The repository's LICENSE
gives the MIT license, read on 2026-12-20.

**Statement.** Let $C$ be the infimum of $\|\rho*\rho\|_\infty$ over
nonnegative probability densities supported on $[0,1]$ and extended by
zero, with essential supremum as the norm. For $A_N\subseteq[1,N]\cap
\mathbb Z$, let $n=|A_N|\to\infty$ and suppose $|A_N+A_N|\sim n^2/2$.
Then $\limsup n/\sqrt N\le\sqrt{2/C}$ for every such family and
$n/\sqrt N\to\sqrt{2/C}$ for some such family along all positive integers.

**Upper bound.** In `README.md`, “Upper bound”, counting sums
bounds $n/\sqrt N$. At any positive cluster value $c$, pass to a
further subsequence on which the empirical measures on the points
$a/N$ converge weakly to $\mu$. Their convolution squares converge
to $\mu*\mu$. Keeping one unordered pair per sum loses at most
$2(\binom{n+1}2-|A_N+A_N|)=o(n^2)$ ordered pairs. Testing with
continuous nonnegative functions and bounding the remaining mass
by $2/n^2$ at each grid point gives
$\mu*\mu\le(2/c^2)\,dx$. Even for singular $\mu$, smoothing by a
continuous probability density on $[0,\eta]$ and compressing the
result to $[0,1]$ gives $C\le(1+\eta)2/c^2$. Letting $\eta$
decrease to zero proves the upper bound.

**Attainment.** In “Passing to the continuous constant” the density
of height $Lw_i$ on cell $i$ of width $1/L$ has convolution peak
$L\|w*w\|_\infty$ for discrete convolution. Its convolution square
is linear between the knots $(k+1)/L$ where it equals $L(w*w)_k$.
Conversely the same smoothing and compression increase a finite
peak by a factor of at most $1+\eta$. Equal-cell averages of the
resulting continuous density converge uniformly and their
convolution squares converge uniformly too. Hence
$C=\inf_{L,w}L\|w*w\|_\infty$. Apply the
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_819_realization|finite-vector construction]]
to vectors approaching this infimum. Take increasing thresholds
so that both the size and sumset ratios for vector $j$ are within
$1/j$ of their limits for every later length. Using the last
threshold reached gives a single family attaining the coefficient.

**Formalization.** The
[Lean statement](https://github.com/1337isnot1337/solved-conjectures/blob/8ff6e87fa26c85e61006c8315671c01f7ff05f54/lean/Conjectures/SumCurveMain.lean)
of
`SumCurve.erdos840` uses `best_real` and `sharp_discrete` for this passage.

**Bears on.** [[../wiki/problems/additive_bases/E0840/_index|Problem 840]]
asks for the asymptotic size. Since $\binom n2\sim n^2/2$, the hypothesis
matches the question. The numerical value of $C$ is left open.

**Read status.** Proof verified for both bounds in the
[[../wiki/problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/review|review]]
and [[../wiki/problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026, sections “Shared realization” and “Problem 840”.
The [[../wiki/problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/_index|reading record]]
identifies the written edition. The concluding Lean statements were
read separately on 20 December. No Lean replay is credited.
