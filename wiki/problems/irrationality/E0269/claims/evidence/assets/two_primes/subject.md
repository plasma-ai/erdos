# Problem 269

Frozen 2026-12-22 at 04:56:43 UTC. No native L-claim rows.

## wiki/problems/irrationality/E0269/_index.md (lines 24–33)

**Statement.** Let $P$ be a finite set of primes with $\lvert P\rvert \geq 2$
and let $\{a_1<a_2<\cdots\}=\{ n\in \mathbb{N} : \textrm{if }p\mid n\textrm{
then }p\in P\}$. Is the sum

$$
\sum_{n=1}^\infty \frac{1}{[a_1,\ldots,a_n]},
$$

where $[a_1,\ldots,a_n]$ is the lowest common multiple of $a_1,\ldots,a_n$,
irrational?

## wiki/problems/irrationality/E0269/claims/2026_11_20_jenw1n.md (lines 28–29)

**Claim.** The answer to [[problems/irrationality/E0269/_index|Problem 269]] is
yes: for every finite set $P$ of at least two primes the sum is irrational.

## wiki/problems/irrationality/E0269/claims/2026_06_26_fan.md (lines 27–47)

**Claim.** Let $P=\{p,q\}$ with primes $p<q$, and let $S$ be the sum of
[[problems/irrationality/E0269/_index|Problem 269]] for this $P$, with every
term retained, including those at which the running lcm repeats. Then $S$ is
transcendental, and in particular irrational. Steve Fan posted the proof in the
problem's thread on 26 June 2026. With $\beta=\log q/\log p$, which is
irrational, the running lcm at $a_n=p^iq^j$ is
$p^{i+\lfloor j\beta\rfloor}q^{j+\lfloor i/\beta\rfloor}$, so $S=S_1S_2$ with

$$
S_1=\sum_{i\ge0}p^{-i}q^{-\lfloor i/\beta\rfloor},\qquad
S_2=\sum_{j\ge0}p^{-\lfloor j\beta\rfloor}q^{-j}.
$$

For the Hecke–Mahler series
$F_\theta(z_1,z_2)=\sum_{i\ge1}z_1^i\sum_{1\le j\le i\theta}z_2^j$, the post
shows that $S_2=1+1/(q-1)-(p-1)F_\beta(1/q,1/p)$ and, from the reflection
identity $F_\theta(z_1,z_2)+F_{1/\theta}(z_2,z_1)=z_1z_2/((1-z_1)(1-z_2))$,
that $(p-1)S_1+(q-1)S_2=p+q-1$. So $S$ is a quadratic polynomial with rational
coefficients in $S_2$. The post takes the transcendence of $F_\beta(1/q,1/p)$
from the classical theory of Hecke–Mahler series, naming no theorem, and
concludes that $S_2$ and then $S$ are transcendental.

## wiki/problems/irrationality/E0269/claims/2026_06_26_fan.md (lines 52–98)

The full post appears in the
[submission note](../../../2026_06_26_fan.md). The quoted proof there
agrees with the extract at the freeze.

## Partial written subject only

Use Steve Fan's [26 June 2026 post](https://www.erdosproblems.com/forum/thread/269#post-7218),
quoted in that note, for exactly two primes. The term indexed by 1 is present
and repeated least common multiples keep their multiplicities. The
[20 November 2026 record](https://conjectures.io/results/c16c51a8-730f-4a9c-8f3c-b6d417249936)
for the general assertion supplies no written argument here. The
two-prime calculation alone leaves every larger cardinality outside
this examination.

The literature premise in bl.pdf is Y. Bugeaud and M. Laurent,
[Transcendence and continued fraction expansion of values of Hecke-Mahler series](https://arxiv.org/pdf/2203.12901v1),
24 March 2022, pp. 1–3, definitions and Theorem 1.1. For the theorem's
slope use $\theta=1/\beta=\log p/\log q$, intercept zero and
arguments $(1/p,1/q)$ in that order. Both coordinates are nonzero
algebraic numbers below one. The slope lies in the required interval
and is irrational by unique factorization. Check the reflection step
back to Fan's order of arguments and the nonconstant polynomial step.
