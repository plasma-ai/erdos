# Mathematical subject for Problem 885

Frozen 2026-12-22 00:48 UTC.

Registry PALOMAR-2026-12-09-000014-v2, max-otc/crx-erdos-885 at ca54c7ea50fbadb27f6ada2d808367d736ee0b03, archive member Challenge.lean.
Target Erdos885.not_erdos_885.

# wiki/problems/divisors/E0885/_index.md

**Statement.** For integer $n\geq 1$ we define the factor difference set of $n$
by

$$
D(n) = \{\lvert a-b\rvert : n=ab\}.
$$

Is it true that, for every $k\geq 1$, there exist integers $N_1<\cdots<N_k$ such
that

$$
\lvert \cap_i D(N_i)\rvert \geq k?
$$

# wiki/problems/divisors/E0885/claims/2026_12_13_guillabert.md

**Claim.** Max Guillabert claims a negative answer to
[[problems/divisors/E0885/_index|Problem 885]]. Some $k\ge1$ admits no set
of $k$ distinct positive integers sharing $k$ or more factor differences.

# library/divisors/guillabert_2026_crx_erdos_885/not_erdos_885.md

**Statement.** For a positive integer $n$ put
$D(n)=\{|a-b|:a,b\in\mathbb N,\ ab=n\}$. The Lean theorem negates the
assertion that for every $k\ge1$ there is a set $S$ of $k$ positive
integers with $\lvert\bigcap_{n\in S}D(n)\rvert\ge k$.
