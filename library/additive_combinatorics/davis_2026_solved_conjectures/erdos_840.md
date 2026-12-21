---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_840
title: Davis's sharp coefficient for quasi-Sidon sets
desc: |
  Davis claims the optimal quasi-Sidon coefficient is $\sqrt{2/C}$, where
  $C$ is the infimum of the convolution peaks of probability densities on
  the unit interval.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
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
Davis claims $\limsup n/\sqrt N\le\sqrt{2/C}$ for every such family and
$n/\sqrt N\to\sqrt{2/C}$ for some such family along all positive integers.

**Proof pointer.** The upper bound passes to a weak limit of the empirical
measures of the scaled sets. For the lower bound the three notes on sparse
differences, placement and lifting construct a family for each finite
probability vector $w$ of length $L$, with coefficient
$\sqrt{2/(L\|w*w\|_\infty)}$ using discrete convolution. Step densities,
smoothing and rescaling identify the infimum of the denominators with $C$.
The
[Lean statement](https://github.com/1337isnot1337/solved-conjectures/blob/8ff6e87fa26c85e61006c8315671c01f7ff05f54/lean/Conjectures/SumCurveMain.lean)
of
`SumCurve.erdos840` uses `best_real` and `sharp_discrete` for this passage.

**Bears on.** [[../wiki/problems/additive_bases/E0840/_index|Problem 840]]
asks for the asymptotic size. Since $\binom n2\sim n^2/2$, the hypothesis
matches the question. The numerical value of $C$ is left open.

**Read status.** Claims checked in the original note and online edition on
2026-12-20. The proof outline and concluding Lean statements were read.
The construction was not verified and the proof was not replayed.
