# Mathematical subject for Problem 725

Frozen 2026-12-22 02:23 UTC.

Registry PALOMAR-2026-12-06-000074-v1, MrMineev/erdos725 at 0f1d00c1d0d34ea2a5dfd5a6c66296522272620c, archive member Challenge.lean.
Targets Erdos725Target.erdos_725, Erdos725Target.latinSquares.

**Statement.** Give an asymptotic formula for the number of $k\times n$ Latin
rectangles.

**Claim.** Mineev and Devin claim that for every $0\le k=k(n)\le n$,
$L_{k,n}\sim\Phi(\min(k,n-1),n)$ as $n\to\infty$, with $\Phi$ as in
the submission below. This covers all labeled rectangles in
Problem 725.

> For $0 \le k \le n$, define
> $$
> \Phi(k,n) = \frac{(n!)^k \left(\frac{n!}{(n-k)!}\right)^{2n} ((n-k)n)!}
> {(n^2)!} \exp\left(-\frac{k}{2} + \frac{k}{3n}\right).
> $$

# theorem_1_1

**Statement.** The paper claims that
$\sup_{0\le k<n}|L(k,n)/\Phi(k,n)-1|\to0$ as $n\to\infty$. The Lean
theorem `Erdos725Target.erdos_725` in `Solution.lean` states that for
every function $k:\mathbb N\to\mathbb N$ with $k(n)\le n$ for all $n$,

$$
L(k(n),n)\sim\Phi(\min(k(n),n-1),n).
$$

# corollary_1_2

**Statement.** The paper states that the number of labeled Latin squares
of order $n$ satisfies

$$
L(n,n)=L(n-1,n)\sim e^{5/6-n/2}\frac{(n!)^{3n}}{(n^2)!}
\quad(n\to\infty).
$$
