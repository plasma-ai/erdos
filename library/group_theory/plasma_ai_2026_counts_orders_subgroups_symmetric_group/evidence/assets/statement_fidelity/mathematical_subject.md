# Mathematical subject

Frozen 2026-12-05T05:47:42Z.

## wiki/problems/group_theory/E1162/_index.md

**Statement.** Give an asymptotic formula for the number of subgroups of $S_n$.
Is there a statistical theorem on their order?

**Formulation.** Two questions: an asymptotic formula for the number $f(n)$ of
subgroups of $S_n$, and whether there is a statistical theorem on their orders.
The second does not say what would count. The problem is Erdős and Turán's, and
the statistical theorems of their program on symmetric groups are limit laws,
such as their law for the order of a random permutation; the second question is
read in that sense, as asking for a limit law for the order of a uniformly
random subgroup of $S_n$. Read as Bloom's catalog words it, any statistical
statement about the orders would answer it yes, among them Roney-Dougal and
Tracey's Theorem 6 (below), an unrefereed preprint result that would make the
question claimed.

## wiki/problems/group_theory/E1162/claims/2026_12_05_plasma_ai.md

**Claim.** Let $s_n$ be the number of subgroups of the symmetric group $S_n$,
each counted once as a subgroup of the permutations of $n$ labeled points, so
that conjugate subgroups count separately. Put $R=\lfloor n/2\rfloor$, let
$G_R$ be the number of subspaces of $\mathbb F_2^R$, and let

$$
M_n=n!\,G_R\,[y^R]\,(1+y/6)^{n-2R}\exp\!\left(\frac y2+\frac{y^2}6+\frac{y^4}{384}\right),
$$

where $[y^R]$ takes the coefficient of $y^R$ in the formal power series; this
is the leading term $L_n$ of Sarid's claim. For $n\ge2$ let $r_n$ be the
positive root of $R=r/2+r^2/3+r^4/96$, put $\mu_n=3R/4+r_n^2/24-r_n/8$ and
$\sigma_n=r_n/\sqrt{24}$, let $\Phi$ be the standard normal distribution
function, and let $H$ be chosen uniformly from the $s_n$ subgroups of $S_n$.
Plasma AI's separate Lean development states seven theorems, with proofs that
no check here has replayed:

- the count: $s_n/M_n\to1$ as $n\to\infty$
  (`Erdos1162.subgroup_count_asymptotic`), and for every $\delta>0$,
  eventually $(1-\delta)M_n\le s_n$
  (`Erdos1162.subgroup_count_benchmark_lower`);
- the order law: for every real $t$,
  $\Pr\big((\log_2|H|-\mu_n)/\sigma_n\le t\big)\to\Phi(t)$
  (`Erdos1162.subgroup_order_gaussian`); for every real $t$ and every
  $\delta>0$, eventually at least $(\Phi(t)-\delta)M_n$ subgroups satisfy
  $(\log_2|H|-\mu_n)/\sigma_n\le t$ (`Erdos1162.subgroup_order_count_lower`);
  and the same limit as in the first, given $s_n/M_n\to1$ as a hypothesis
  (`Erdos1162.subgroup_order_gaussian_of_counting_asymptotic`);
- the concentration: for every $\eta>0$ and every $\delta>0$, eventually at
  least $(1-\delta)M_n$ subgroups satisfy $|\log_2|H|/n-3/8|<\eta$
  (`Erdos1162.subgroup_order_concentration_count_lower`); and, given
  $s_n/M_n\to1$, $\Pr\big(|\log_2|H|/n-3/8|<\eta\big)\to1$ for every $\eta>0$
  (`Erdos1162.subgroup_order_concentration_of_counting_asymptotic`).

The order-law theorems take $r$ as any sequence with $r_n>0$ satisfying the
equation above for every $n\ge2$, with free values at $n=0$ and $n=1$; these
conditions fix $r_n$ for $n\ge2$. The existence of such a sequence, the
unconditional concentration of $\log_2|H|/n$ at $3/8$, which is the
composition of the count with the conditional form, and the development's
local limit theorems are not among the compared theorems.

**Covers.** The problem's first question asks for an asymptotic formula for
the number of subgroups of $S_n$. The two count theorems bear on it: they state
$s_n\sim M_n$, a relative limit against a leading term defined by a
coefficient extraction, with no rate of convergence. They do not state Sarid's
relative error $O(2^{-cn})$, nor his saddle-point or elementary approximations
of $L_n$. The second question asks whether there is a statistical theorem on
the orders of the subgroups, which the page's Formulation reads as asking for a
limit law for the order of a uniformly random subgroup. Under that reading the
three order-law theorems bear on it: they state that the standardized
$\log_2|H|$ converges in distribution to the standard normal law, as
convergence of the distribution function at every real threshold, with an
explicit centering and scale. The two concentration theorems state the weaker
law $\log_2|H|/n\to3/8$ in probability, in the conditional and lower-count
forms above. The theorems give no rate in any of the limits, no local limit
theorem for the order, and no count of subgroups up to conjugacy or
isomorphism.

## library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/count_asymptotic.md

## Statement

For $n\ge0$ let $s_n$ be the number of subgroups of the symmetric group $S_n$
on $n$ points, each subgroup counted once, so that conjugate subgroups count
separately. Put $R=\lfloor n/2\rfloor$ and $\varepsilon=n-2R$, let $G_R$ be the
number of subspaces of $\mathbb F_2^R$, of every dimension, and let

$$
M_n=n!\,G_R\,[y^R]\,(1+y/6)^{\varepsilon}\exp\!\left(\frac y2+\frac{y^2}6+\frac{y^4}{384}\right),
$$

where $[y^R]$ takes the coefficient of $y^R$ in the formal power series. This
is the leading term $L_n$ of Amir Sarid's manuscript. Then:

1. $s_n/M_n\to1$ as $n\to\infty$;
2. for every $\delta>0$ there is $N$ such that $(1-\delta)M_n\le s_n$ for every
   $n\ge N$.

Item 2 is the lower half of item 1, stated on its own because its proof uses
no upper bound on $s_n$.

The statements give no rate of convergence and no closed-form, saddle-point or
elementary approximation of $M_n$. That $M_n>0$ for every $n$ is not one of the
statements; the development proves it in the course of its proofs.

**Source.** The separate formalization identified on the
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/_index|source card]]:
`Solution.lean` exports `Erdos1162.subgroup_count_asymptotic` (item 1) and
`Erdos1162.subgroup_count_benchmark_lower` (item 2), stated at lines 102-103 and
120-123 of `Challenge.lean`. Item 1 is the proposition
`SubgroupCountingAsymptotic` (`Challenge.lean`, lines 96-98): the real sequence
`Nat.card (Subgroup (Equiv.Perm (Fin n))) / subgroupCountBenchmark n` tends to
`1` along `atTop`. Item 2 is the eventual inequality
`(1 - δ) * subgroupCountBenchmark n ≤ Nat.card (Subgroup (Equiv.Perm (Fin n)))`
for every real `δ > 0`. Here $S_n$ is `Equiv.Perm (Fin n)`, the permutations of
$\{0,\ldots,n-1\}$, and $s_n$ is the cardinality of the type of its Mathlib
subgroups. $M_n$ is `subgroupCountBenchmark n` (`Challenge.lean`, lines
87-92): $R$ is the natural-number division `n / 2`, $\varepsilon$ is `n % 2`,
$G_R$ is `Nat.card (Submodule (ZMod 2) (Fin R → ZMod 2))`, and the coefficient
is `PowerSeries.coeff R` of
`(1 + C (1/6) * X) ^ ε * (exp ℝ).subst (C (1/2) * X + C (1/6) * X ^ 2 + C (1/384) * X ^ 4)`,
where the substituted series has zero constant term, so that the substitution is
the composition of power series. `Erdos1162/Statement.lean` (lines 26-53)
repeats these definitions for `Solution.lean`, word for word.

## library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/order_gaussian_law.md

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

## library/group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/order_concentration.md

## Statement

Let $s_n$ and $M_n$ be as on the
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/count_asymptotic|count asymptotic]]'s
page, and choose $H$ uniformly from the $s_n$ subgroups of $S_n$. Then:

1. for every $\varepsilon>0$ and every $\delta>0$ there is $N$ such that, for
   every $n\ge N$, at least $(1-\delta)M_n$ subgroups $H$ of $S_n$ satisfy
   $|\log_2|H|/n-3/8|<\varepsilon$;
2. if $s_n/M_n\to1$, then for every $\varepsilon>0$,
   $\Pr\big(|\log_2|H|/n-3/8|<\varepsilon\big)\to1$ as $n\to\infty$.

Item 1 uses no upper bound on $s_n$. Item 2 says that, given the count
asymptotic, $\log_2|H|/n$ tends to $3/8$ in probability.

The unconditional statement, that $\log_2|H|/n\to3/8$ in probability, is not
one of the compared statements. It follows by applying item 2 to item 1 of the
count asymptotic's page, two compared statements, and it also follows from the
Gaussian order law, since $\mu_n/n\to3/8$ and $\sigma_n/n\to0$.

**Source.** The separate formalization identified on the
[[group_theory/plasma_ai_2026_counts_orders_subgroups_symmetric_group/_index|source card]]:
`Solution.lean` exports `Erdos1162.subgroup_order_concentration_count_lower`
(item 1) and `Erdos1162.subgroup_order_concentration_of_counting_asymptotic`
(item 2), stated at lines 151-155 and 159-162 of `Challenge.lean`. The event is
`|Real.logb 2 (Nat.card H) / n - 3 / 8| < ε`, with `n` cast to a real number
and a strict inequality; at $n=0$ Lean's division by zero gives $0$, which does
not affect either statement. Item 1 bounds the cardinality of the subtype of
subgroups in the event below by `(1 - δ) * subgroupCountBenchmark n`
eventually along `atTop`, for real `ε > 0` and `δ > 0`. Item 2 takes
`hcount : SubgroupCountingAsymptotic` and asks that `fraction n` of the event
tend to `1`. `fraction` is described on the Gaussian order law's page and
`subgroupCountBenchmark` and `SubgroupCountingAsymptotic` on the count
asymptotic's page; `Erdos1162/Statement.lean` (lines 26-53) repeats them for
`Solution.lean`, word for word.
