# Problem 1133

Frozen 2026-12-22 02:32:20 UTC.

## wiki/problems/polynomials/E1133/_index.md

**Statement.** Let $C>0$. There exists $\epsilon>0$ such that if $n$ is
sufficiently large the following holds.

For any $x_1,\ldots,x_n\in [-1,1]$ there exist $y_1,\ldots,y_n\in [-1,1]$ such
that, if $P$ is a polynomial of degree $m<(1+\epsilon)n$ with $P(x_i)=y_i$ for
at least $(1-\epsilon)n$ many $1\leq i\leq n$, then

$$
\max_{x\in [-1,1]}\lvert P(x)\rvert >C.
$$

## wiki/problems/polynomials/E1133/claims/2026_04_29_chojecki.md

**Claim.** For every $C>0$ there are $\epsilon>0$ and $n_0$ such that for
every $n\ge n_0$ and every choice of nodes $x_1,\ldots,x_n\in[-1,1]$,
counted with multiplicity, there are labels $y_1,\ldots,y_n\in[-1,1]$ such
that every real or complex polynomial $P$ with $\deg P<(1+\epsilon)n$ and
$P(x_i)=y_i$ for at least $(1-\epsilon)n$ indices has
$\max_{[-1,1]}\lvert P\rvert>C$. This is Theorem 1.1 of the note *A
Bernstein-density proof of Erdős's robust interpolation obstruction* (29
April 2026, no author byline, hosted at ulam.ai).

## Premises and finite assertion

The input included Section 2 and Proposition 3.1 in Section 3 of the
[April 29 draft](https://www.ulam.ai/research/erdos1133.pdf).
Here $B_\tau$ consists of entire functions of type at most $\tau$
bounded on the real line, with their real sup norm. The premises are
the exponential bound in horizontal strips, the Bernstein derivative
inequality and the strict density bound for interpolation of bounded
data on a separated real sequence. The finite assertion is the
obstruction for blocks of nodes in Proposition 3.1.

## Written deduction of Proposition 3.1 and Theorem 1.1

Write $B_1=\mathcal B_1$ with the real-line sup norm. If the
finite obstruction failed, for each large $L$ there would be $L$ sorted
points $0=u_1\le\cdots\le u_L\le\pi(1+1/L)L$ interpolating every real
label vector in $[-1,1]^L$ by functions in the $C$-ball of $B_1$.
Bernstein's derivative inequality and opposite labels give separation
at least $2/C$. Put $s=\pi(1+1/\sqrt L)$, and maximize $u_i-si$.
Then $i\le1+\pi(L+1)/s$, so $L-i\to\infty$, and
$u_{i+j}-u_i\le sj$ for every available $j\ge0$. Translate by $-u_i$
and pass diagonally to a limit $\lambda_j$ for each fixed $j$.
This sequence is separated with $0=\lambda_0$, $\lambda_j\le\pi j$.
Its upper uniform density is at least $1/\pi$.

For any prescribed real labels in $[-1,1]$ on the limit sequence,
interpolate the corresponding finite tails, extending the data
arbitrarily to the preceding points. The translated interpolants obey
$|f(x+iy)|\le C e^{|y|}$ by the Bernstein space strip estimate.
Montel gives a subsequential entire limit in the same ball attaining
the labels at the limiting points. Scaling and taking real and imaginary
data separately gives interpolation for every bounded complex sequence.
This contradicts Beurling's necessary density $D^+<1/\pi$.

Thus some fixed $L,\eta>0$ forbid universal interpolation in the
$C$-ball for every multiset of $L$ points of diameter at most
$\pi(1+\eta)L$. Sort $\arccos x_i$, split into disjoint full blocks
of size $L$ and scale by $M=\lceil(1+\epsilon)n\rceil$. Total span
is at most $\pi M$. At least
$\lfloor n/L\rfloor-M/((1+\eta)L)$ full blocks meet the diameter bound,
more than $\epsilon n$ for all large $n$ if
$0<\epsilon<\eta/(1+(1+\eta)L)$. Assign a forbidden pattern to each
such block and arbitrary labels elsewhere. For any proposed bounded
polynomial the function $t\mapsto P(\cos(t/M))$ lies in the $C$-ball
of $B_1$. It must miss one index per chosen block. Repeated nodes are
allowed throughout.
