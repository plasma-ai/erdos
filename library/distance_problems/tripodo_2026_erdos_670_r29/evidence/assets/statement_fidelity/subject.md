# Mathematical subject for Problem 670

Frozen 2026-12-22 02:23 UTC.

Registry PALOMAR-2026-11-11-000002-v1, jjtripodo-lgtm/erdos-670-r29 at 6d629227b1e8d21ab9f09d8a3a667015e78e468a, archive member Challenge.lean.

Targets Erdos670.erdos_670.variants.tripodo, Erdos670.erdos_670.

**Statement.** Let $A\subseteq \mathbb{R}^d$ be a set of $n$ points such that
all pairwise distances differ by at least $1$. Is the diameter of $A$ at least
$(1+o(1))n^2$?

**Formulation.** erdosproblems.com reads the question as asking whether, in
every fixed dimension $d$, the diameter is at least $(1+o(1))n^2$, with the
$o(1)$ term tending to $0$ as $n\to\infty$, possibly at a rate depending on $d$.

**Claim.** Under the reading that
Problem 670 adopts, with the
dimension $d$ fixed and $n\to\infty$, the answer is no: in one fixed dimension
there are arbitrarily large $n$-point sets whose pairwise distances differ by at
least $1$ and whose diameter is at most $(1-\delta)n^2$ for a fixed $\delta>0$.

Theorem 1.4: for every $N$ there are
$n\ge\max\{N,600\}$ and an $n$-point set in $\mathbb R^{29}$ with minimum
distance at least $1$, distances of different pairs differing by at least $1$,
and diameter below $(499/500)n^2$. Its Corollary 1.6 concludes that the
fixed-dimension statement fails with $d=29$.
