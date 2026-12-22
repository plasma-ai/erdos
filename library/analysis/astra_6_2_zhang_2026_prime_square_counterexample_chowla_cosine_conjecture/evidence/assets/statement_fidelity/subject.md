# Mathematical subject for Problem 510

Frozen 2026-12-22 02:23 UTC.

Registry PALOMAR-2026-11-26-000032-v1, shengtongz/chowla-cosine-counterexample at 23b05e1a1668ee82b595de99a9e870db95adb927, archive member Challenge.lean.
Targets Erdos510.erdos_510, cosine_counterexample.

**Statement.** If $A\subset \mathbb{Z}$ is a finite set of size $N$ then is
there some absolute constant $c>0$ and $\theta$ such that

$$
\sum_{n\in A}\cos(n\theta) < -cN^{1/2}?
$$

**Statement (modified).** If $A\subset \mathbb{N}$ is a finite set of
positive integers of size $N$ then is there some absolute constant $c>0$ and
$\theta$ such that

$$
\sum_{n\in A}\cos(n\theta) < -cN^{1/2}?
$$

**Claim.** Astra 6.2 and Zhang claim that for every $\varepsilon>0$
there are arbitrarily large finite sets $A$ of positive integers with
$\sum_{a\in A}\cos(2\pi at)>-\varepsilon\sqrt{|A|}$ for every real $t$.

# erdos_510

**Statement.** In the
registered development,
`Erdos510.erdos_510` in `Challenge.lean` and `Solution.lean` asserts that
there is no $c>0$ for which, for every sufficiently large natural number $N$
and every $N$-element $A\subset\mathbb N$ excluding zero, some real
$\theta$ satisfies $\sum_{n\in A}\cos(n\theta)<-c\sqrt N$.

# theorem_1

**Statement.** The
manuscript,
p. 1, Theorem 1 and (1), writes $f_A(t)=\sum_{a\in A}\cos(2\pi at)$ on
$\mathbb R/\mathbb Z$. For each sufficiently large $T$ it claims that
arbitrarily large prime squares $P=p^2$ admit sets of integers
$A\subset[1,\lceil PT^2\rceil]$ with

$$
|A|\asymp P/T,\qquad
\min_t f_A(t)\ge -C\frac{\log T}{\sqrt T}\sqrt{|A|},
$$

with absolute constants.
