# Mathematical subject

Frozen 2026-12-21 UTC.

# wiki/problems/set_systems/E0624/_index.md

**Statement.** Let $X$ be a finite set of size $n$ and $H(n)$ be such that there
is a function $f:\{A : A\subseteq X\}\to X$ so that for every $Y\subseteq X$
with $\lvert Y\rvert \geq H(n)$ we have

$$
\{ f(A) : A\subseteq Y\}=X.
$$

Prove that

$$
H(n)-\log_2 n \to \infty.
$$

# wiki/problems/set_systems/E0624/claims/2026_11_13_howe_huffman_kohlmeyer_kruer.md

**Claim.** The authors claim that the conclusion of
[[problems/set_systems/E0624/_index|Problem 624]] is false: $H(n)-\log_2n$
does not tend to infinity. For every $k\ge2000$ and $n=2^{100k}$, some map $f$
from the subsets of an $n$-element set $X$ to $X$ sends the subsets of every
$Y\subseteq X$ with $|Y|\ge100k+1217$ onto $X$. So
$H(2^{100k})\le\log_2(2^{100k})+1217$, and the gap stays at most $1217$ along an
unbounded sequence.

# library/set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/erdos_624.md

**Statement.** For $n>0$, let $H(n)$ be the least $m$ for which some
map from all subsets of an $n$-set to its points takes every value on the
subsets of each set of size at least $m$. Chen claims that for every
integer $k\ge30$, $H(2^{8k})\le8k+31$, so that $H(n)-\log_2 n$ does
not tend to infinity.
