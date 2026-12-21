---
name: problems/discrepancy/E0995/claims/2004_08_31_quas_wierdl
title: Quas and Wierdl's divergence theorem applied to the doubling map
desc: |
  Quas and Wierdl's theorem gives a counterexample along the dilates
  $2^{2^j}$ to every prescribed positive scale $o(N\sqrt{\log N})$,
  including $N\sqrt{\log\log N}$.
authors:
- Anthony Quas
- Máté Wierdl
status: claimed
claim: disproved
scope: partial
settles: [example]
published: 2004-08-31
submitted: null
links:
- url: https://arxiv.org/abs/math/0409001
  kind: preprint
  date: 2004-08-31
- url: https://doi.org/10.1017/S0143385709000054
  kind: paper
  date: 2009-06-23
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** Quas and Wierdl's Theorem B(2) applies to $T(x)=\{2x\}$ on
$[0,1)$ with Lebesgue measure. This map preserves measure and is aperiodic
since each $T^m$, $m\ge1$, fixes only finitely many points. At $p=2$ and
times $2^j$, the theorem gives, for each positive $M_N=o(N\sqrt{\log N})$,
an $f\in L^2$ such that almost everywhere

$$
\limsup_{N\to\infty}
\frac{1}{M_N}\sum_{j=1}^N f(\{2^{2^j}x\})=+\infty.
$$

Take $M_N=N\sqrt{\log\log N}$ for large $N$. Subtracting the mean of $f$
changes the sum by $O(N)=o(M_N)$, so a centered example also follows.
The dilates square at each step and are lacunary.

**Covers.** This answers the example in
[[problems/discrepancy/E0995/_index|Problem 995]] no. For the open-ended
growth question, Theorem 2.3 gives the universal $o(N\sqrt{\log N})$
bound by using weights $t^{-1/2}$ at lengths $2^t$ on $|f|$.

**Depends on.**
[[../library/analysis/quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages/theorem_b|Theorem B(2)]]
supplies the fixed times and the divergence.
[[../library/analysis/quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages/theorem_2_3|Theorem 2.3]]
allows averages of distinct dilations.

**Dating.** The date is the arXiv submission of 31 August 2004. The
preprint states the general theorem. The application to the doubling map
is explicit in a
[catalog submission](https://github.com/TheJustinSunPrize/awards/pull/5622)
of 21 November 2026 and in
[[problems/discrepancy/E0995/claims/2026_12_08_hoystad|Høystad's account]].

**Standing.** Claimed. The journal article appeared online in 2009.
The statements used here were read in the preprint. The journal text and
the proof of the divergence theorem were not checked here.
