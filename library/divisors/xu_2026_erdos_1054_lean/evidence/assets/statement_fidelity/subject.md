# Mathematical subject for Problem 1054

Frozen 2026-12-22 02:23 UTC.

Registry PALOMAR-2026-10-05-000005-v1, linrock/math-proofs at 0917cd01090b52088aa82b09c8c84689047b8171, archive member erdos-1054/Challenge.lean.

## Registered targets

- `Erdos1054.Palomar.answer_i`
- `Erdos1054.Palomar.answer_ii`
- `Erdos1054.Palomar.answer_iii`
- `Erdos1054.Palomar.official_answer_i`
- `Erdos1054.Palomar.official_answer_ii`
- `Erdos1054.Palomar.official_answer_iii`
- `Erdos1054.Palomar.limsup_on_every_density_one`
- `Erdos1054.Palomar.odd_subtype_limsup`
- `Erdos1054.Palomar.f_undefined_at_2`
- `Erdos1054.Palomar.f_undefined_at_5`
- `Erdos1054.Palomar.quantitative_odd_sharp_second_moment_logarithmic_endpoint`
- `Erdos1054.Palomar.quantitative_odd_sharp_second_moment_logarithmic_endpoint_eventual_count`
- `Erdos1054.Palomar.quantitative_odd_almost_full_three_plus_epsilon`
- `Erdos1054.Palomar.quantitative_odd_pure_power_six`
- `Erdos1054.Palomar.small_ratio_count_le_cubic`
- `Erdos1054.Palomar.small_ratio_upper_density_le_cubic`
- `Erdos1054.Palomar.littleO_on_subtype_imp_represented_density_zero`
- `Erdos1054.Palomar.f_sigma_le`
- `Erdos1054.Palomar.frequently_represented_small_ratio`
- `Erdos1054.Palomar.cofactor_two_lower_density_eq_even_aliquot`
- `Erdos1054.Palomar.cofactor_two_upper_density_eq_even_aliquot`

**Statement.** Let $f(n)$ be the minimal integer $m$ such that $n$ is the sum of
the $k$ smallest divisors of $m$ for some $k\geq 1$.

Is it true that $f(n)=o(n)$? Or is this true only for almost all $n$, and
$\limsup f(n)/n=\infty$?

**Formulation.** The second sentence can be read as one question, whether
$f(n)=o(n)$ holds only for almost all $n$ with $\limsup f(n)/n=\infty$, or as
two.

[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/1054.lean)
states three parts: (i) is $f(n)=o(n)$? (ii) is $f(n)=o(n)$ along a set of
density one? (iii) is $\limsup f(n)/n=\infty$, stated there along a set of
density one? This page follows that three-part reading, with parts i, ii and
iii.

$f(n)$ is
undefined at $n=2$ and $n=5$; formal-conjectures gives it the value $0$ there.

**Claim.** $f(n)$ is not
$o(n)$; it is not $o(n)$ on any set of natural density one; and
$\limsup f(n)/n=\infty$ along every set of density one. Its README adds a
lower density at least $c/(A^3(1+\log A)^4)$ for the odd $n$ with
$f(n)>An$, a small-ratio bound
$\#\{n\le X: 0<f(n)\le\delta n\}\le C\delta^3X$, and $f(2)=f(5)=0$ in the
formal-conjectures convention for unrepresented values.
