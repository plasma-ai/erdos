# Mathematical subject for Problem 973

Frozen 2026-12-22 00:54:37 UTC.

## Problem 973, statement

**Statement.** Does there exist a constant $C>1$ such that, for every $n\geq 2$,
there exists a sequence $z_i\in \mathbb{C}$ with $z_1=1$ and $\lvert z_i\rvert
\geq 1$ for all $1\leq i\leq n$ with

$$
\max_{2\leq k\leq n+1}\left\lvert \sum_{1\leq i\leq n}z_i^k\right\rvert < C^{-n}?
$$

## Claim and scope

The answer is negative. For every $\lambda>0$ there is $N(\lambda)$
such that for all $n\ge N(\lambda)$ and all $|z_j|\ge1$,
$\max_{2\le k\le n+1}|p_k|>e^{-\lambda n}$, where
$p_k=\sum_{j=1}^n z_j^k$. This includes the case $z_1=1$.

This is the bound of Luo, Yang and Zhu, *Exterior power sums*,
arXiv:2607.22017v1, Theorem 1.1. The argument combines their
normal-family method with the residual $F'-F'(0)F$ of Tan, Wang,
Huang and Chen, arXiv:2608.02043v3, Theorem 1.1. Neither paper's
bound is assumed. The sharper residual estimate is outside scope.

## Reconstructed proof

Suppose along $n\to\infty$ all the indicated sums $p_k$ have modulus
at most $e^{-\lambda n}$ for fixed $\lambda>0$. Put
$F(t)=\prod(1-z_jt)=\sum a_jt^j$ and $R=F'+p_1 F$. Formal expansion
of $F'/F$ at zero gives
$[t^j]R=-\sum_{k=2}^{j+1}p_k a_{j+1-k}$ for $0\le j\le n$.
These are all coefficients, so the endpoint $p_{n+1}$ is essential.
For $M=\max_{|t|=1}|F(t)|$ we have $|a_j|\le M$. Hence for
$1\le |t|\le e^{\lambda/4}$,
$|R(t)|\le n(n+1)M e^{-3\lambda n/4}$.

Choose $1<r<e^{\lambda/4}$ and a maximizer $w_n$ of $|F|$ on
$|t|=r$. Its value is at least $M$. Take $\delta>0$ so small that
$1<r-\delta<r+\delta<e^{\lambda/4}$ and
$1-\delta/(r-1)>e^{-\lambda/4}$. As all roots $\alpha_j=1/z_j$
lie in the closed unit disk, on $|t-w_n|<\delta$ each factor
$|t-\alpha_j|$ is at least $e^{-\lambda/4}|w_n-\alpha_j|$.
Consequently $R/(nF)\to0$ uniformly on a fixed open disk after
passing to a subsequence with $w_n$ convergent.

The functions $G_n=F'/(nF)=n^{-1}\sum 1/(t-\alpha_j)$ are locally
bounded on $|t|>1$ by $1/(|t|-1)$. A Montel limit there is constant
on the fixed disk since $G_n+p_1/n=R/(nF)\to0$ there. It is constant
everywhere by the identity theorem, hence zero by the bound at
infinity. Yet $\int_{|t|=2}G_n(t)\,dt=2\pi i$ for every $n$, an
impossibility under locally uniform convergence. This proves the
stronger eventual strict lower bound even without fixing $z_1$.
Indeed take $\lambda=\log C$. Also the infimum of the maximum
has $n$th root tending to one with either normalization convention,
since taking all $z_j=1$ gives an upper bound of $n$, and the lower
limit is at least $e^{-\lambda}$ for every $\lambda>0$.
