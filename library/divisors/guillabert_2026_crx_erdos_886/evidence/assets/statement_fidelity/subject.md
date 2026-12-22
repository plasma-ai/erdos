# Mathematical subject for Problem 886

Frozen 2026-12-22T02:58:24Z.

Repository max-otc/crx-erdos-886 at 31d5dd97c997752523aa71c154dc4436db5a9fa8. Archive member Challenge.lean.

Selected targets only — Erdos886.erdos_886.

Source wiki/problems/divisors/E0886/_index.md lines 24–25

**Statement.** Let $\epsilon>0$. Is it true that, for all large $n$, the number
of divisors of $n$ in $(n^{1/2},n^{1/2}+n^{1/2-\epsilon})$ is $O_\epsilon(1)$?

Source wiki/problems/divisors/E0886/_index.md lines 44–45

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/886.lean).

Source wiki/problems/divisors/E0886/claims/2026_12_12_guillabert.md lines 24–27

**Claim.** Max Guillabert claims that for every $\epsilon>0$ some
$K=K(\epsilon)$ bounds the number of divisors of $n$ strictly between
$\sqrt n$ and $\sqrt n+n^{1/2-\epsilon}$ for all large $n$. This covers
[[problems/divisors/E0886/_index|Problem 886]].

Source library/divisors/guillabert_2026_crx_erdos_886/erdos_886.md lines 17–20

**Statement.** For every real $\epsilon>0$ the theorem asserts the
existence of a natural number $K$ such that, for all sufficiently large
positive integers $n$, at most $K$ positive divisors $d$ of $n$ satisfy
$\sqrt n<d<\sqrt n+n^{1/2-\epsilon}$.
