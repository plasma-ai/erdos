---
name: group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/order_gaussian_law
title: A Gaussian law for the order of a random subgroup of the symmetric group
desc: |
  For a uniformly random subgroup H of S_n, (log_2 |H| - mu_n)/sigma_n
  converges in distribution to the standard normal law, with explicit mu_n
  and sigma_n; stated and proved in the separate Lean formalization with a
  lower-count form and a conditional form.
created: 2026-12-05T05:46:45Z
updated: 2026-12-05T07:53:40Z
---

***

## Statement

Let $s_n$, $R=\lfloor n/2\rfloor$ and $M_n$ be as on the
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/count_asymptotic|count asymptotic]]'s
page, and choose $H$ uniformly from the $s_n$ subgroups of $S_n$. For $n\ge2$
let $r_n$ be the unique positive real number with
$R=r_n/2+r_n^2/3+r_n^4/96$, and put

$$
\mu_n=\frac{3R}4+\frac{r_n^2}{24}-\frac{r_n}8,\qquad
\sigma_n=\frac{r_n}{\sqrt{24}}.
$$

Let $\Phi$ be the standard normal distribution function. Then:

1. for every real $t$,
   $\Pr\big((\log_2|H|-\mu_n)/\sigma_n\le t\big)\to\Phi(t)$ as $n\to\infty$;
2. for every real $t$ and every $\delta>0$ there is $N$ such that, for every
   $n\ge N$, at least $(\Phi(t)-\delta)M_n$ subgroups $H$ of $S_n$ satisfy
   $(\log_2|H|-\mu_n)/\sigma_n\le t$;
3. if $s_n/M_n\to1$, then the conclusion of item 1 holds.

Item 1 says that the standardized base-two logarithm of the order converges in
distribution to the standard normal law. Item 2 uses no upper bound on $s_n$.
Item 3 is item 1 with the count asymptotic as a hypothesis; item 1 is item 3
applied to that asymptotic.

In each item the Lean statement takes $r$ as any real sequence with $r_n>0$ and
$R=r_n/2+r_n^2/3+r_n^4/96$ for every $n\ge2$, its values at $n=0$ and $n=1$
being free. For $n\ge2$ we have $R\ge1$, and the right side increases strictly
and continuously from $0$ to $\infty$ on $r\ge0$, so these conditions fix
$r_n$ and the statements are those above. The existence of such a sequence is
not part of the compared statements. Nor are a local limit theorem, a rate of
convergence or an upper bound on $s_n$.

**Source.** The separate formalization identified on the
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/_index|source card]]:
`Solution.lean` exports `Erdos1162.subgroup_order_gaussian` (item 1),
`Erdos1162.subgroup_order_count_lower` (item 2) and
`Erdos1162.subgroup_order_gaussian_of_counting_asymptotic` (item 3), stated at
lines 109-116, 128-135 and 140-147 of `Challenge.lean`. The sequence $r$ enters
as the argument `r : ℕ → ℝ` with the hypotheses `hpos : ∀ n ≥ 2, 0 < r n` and
`hsaddle : ∀ n ≥ 2, ((n / 2 : ℕ) : ℝ) = r n / 2 + (r n)^2 / 3 + (r n)^4 / 96`.
The probability of item 1 is `fraction n P` (`Challenge.lean`, lines 75-77),
the cardinality of `{H : Subgroup (Equiv.Perm (Fin n)) // P H}` divided by
that of `Subgroup (Equiv.Perm (Fin n))`, as a real number; item 1 asks that
this tend to `((gaussianReal 0 1) (Set.Iic t)).toReal`, the mass of
$(-\infty,t]$ under Mathlib's Gaussian measure of mean $0$ and variance $1$,
which is $\Phi(t)$. $\mu_n$ is `center n (r n)` (`Challenge.lean`, lines
81-82), written `3 * ((n / 2 : ℕ) : ℝ) / 4 + r ^ 2 / 24 - r / 8`; $\sigma_n$ is
written `r n / Real.sqrt 24`; and $\log_2|H|$ is `Real.logb 2 (Nat.card H)`,
where `Nat.card H` is at least $1$. Item 2 bounds the cardinality of the
subtype of subgroups satisfying the event below by
`(((gaussianReal 0 1) (Set.Iic t)).toReal - δ) * subgroupCountBenchmark n`
eventually along `atTop`. Item 3 takes `hcount : SubgroupCountingAsymptotic`
as its first hypothesis. `subgroupCountBenchmark` and
`SubgroupCountingAsymptotic` are described on the count asymptotic's page, and
`Erdos1162/Statement.lean` (lines 26-53) repeats all four definitions for
`Solution.lean`, word for word.

**Proof pointer.** The source's README locates the proof.
`Erdos1162/Saddle.lean`, `Erdos1162/ConditionedLimit.lean` and
`Erdos1162/ConfigurationLaw.lean` prove the Gaussian law for the labeled
configurations, whose four even orbit multiplicities are sampled as
independent Poisson variables conditioned on the degree, the difference of the
two degree-four orbit counts carrying the fluctuation of $\log_2|H|$.
`Erdos1162/ConfigurationEmbedding.lean` turns configurations into subgroups,
which gives item 2, and `Erdos1162/CountTransfer.lean` transfers the law to all
subgroups once the count is asymptotic to $M_n$, which gives item 3.
`Erdos1162/FinalAssembly.lean` assembles the three items. The project's
`blueprint/subgroup_count_and_order.md` gives the argument on paper.

**Read status.** Claims checked: the three target statements and the
definitions they reach were read clause by clause in `Challenge.lean` on
2026-12-05 against the Statement above, and the definitions of
`Erdos1162/Statement.lean` were compared with them. The proofs were not read
line by line. The
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/replay_receipt|mechanical receipt]]
records the build, Comparator, the empty-environment kernel replay and the
standard-axiom closure of all three targets. The graded
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/evidence/verify/statement_fidelity/_index|statement review]]
of 2026-12-05 finds the three targets faithful to the Statement above. Together
they support acceptance of this external result, with no numerical tier. The
paper proofs in the project's `blueprint/` are accepted by no check here.

**Bears on.**

- [[../wiki/problems/group_theory/E1162/_index|Problem 1162]]: the second
  question, which the page's Formulation reads as asking for a limit law for
  the order of a uniformly random subgroup of $S_n$. Item 1 is such a law, a
  central limit theorem for $\log_2|H|$ with explicit centering and scale. The
  source says that Plasma AI proved it and that Max Marquardt's heuristic for a
  restricted even-degree model had predicted the same centering correction and
  leading variance.
