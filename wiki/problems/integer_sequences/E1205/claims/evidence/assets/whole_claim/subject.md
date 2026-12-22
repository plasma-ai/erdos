# Mathematical subject for Problem 1205

Frozen 2026-12-22 00:30 UTC.

# wiki/problems/integer_sequences/E1205/_index.md

**Statement.** Let $F(x)$ be maximal such that there exists, for all $n\leq x$,
a congruence class $a_n\pmod{n}$ such that every $m\leq x$ satisfies at least
$F(x)$ of these congruences.

Estimate $F(x)$.

**Formulation.** The erdosproblems.com wording (page last edited 8 April 2026).
Both $m$ and $n$ range over the positive integers through $x$. One residue
class is chosen for each $n$, and $F(x)$ is the largest multiplicity that
some choice guarantees for every $m$. The class modulo $1$ is satisfied
by every $m$, so $F(x)\ge1$. Erdős's 1980 survey (printed p. 108) defines
the function right after the prime-modulus
version that is Problem 689: "Denote by $F(x)$ the largest integer for which there
is a system of congruences $a_n\pmod n$ (8) (where $n$ runs through the
integers not exceeding $x$) so that every integer $t\le x$ satisfies at
least $F(x)$ of the congruences (8). Now it is a simple exercise to prove
that $F(x)\to\infty$ as $x\to\infty$. The only problem is to determine or
estimate how fast $F(x)$ tends to infinity." The erdosproblems.com statement is
this question with $m$ for $t$.

# wiki/problems/integer_sequences/E1205/claims/2026_04_08_bloom.md

**Claim.** For the function $F(x)$ of
[[problems/integer_sequences/E1205/_index|Problem 1205]], the largest
multiplicity that some choice of one residue class $a_n\pmod n$ for every
positive integer $n\le x$ guarantees for every positive integer $m\le x$,

$$
\log x-O\bigl(\sqrt{\log x\log\log x}\bigr)\le F(x)\le\log x+O(1),
$$

so $F(x)\sim\log x$. This answers "estimate $F(x)$" to the first order and
is erdosproblems.com's reading of its SOLVED label, defined on the page as a
resolution other than a proof or disproof.

**Bloom's argument.** The erdosproblems.com commentary credits the comments
on the prime-modulus analogue, Problem 689, for the idea. It asserts
$F(x)\le\sum_{n\le x}1/n$ by the pigeonhole principle. For the lower bound
it first mentions random classes for $n\le x$ but computes the expectation
using only $n\le x/2$ and states it for $m\le x/2$. It invokes a Chernoff
bound to count exceptions among all $m\le x$ and proposes to cover each
exception $\gg(\log x)^2$ times using the moduli $x/2<n\le x$.

**Rounding.** Plasma AI supplies the correction and example here and the
details of the lower bound below. Write $N=\lfloor x\rfloor$ and
$H_k=\sum_{n=1}^k 1/n$. At $x=3$ choose the unique class modulo $1$, the
odd class modulo $2$ and $2$ modulo $3$. Each of $1,2,3$ is covered twice,
so $F(3)\ge2>11/6=H_3$.

Each full block of $n$ consecutive integers contributes one member of the
chosen class modulo $n$, and a final shorter block contributes at most
one. Thus at most $\lceil N/n\rceil$ of $1,\ldots,N$ lie in that class.
For any choice the minimum coverage is at most the average, so

$$
F(x)\le\frac1N\sum_{n=1}^N\left\lceil\frac Nn\right\rceil
\le H_N+1=\log x+O(1).
$$

**Concentration.** Put $M=\lfloor N/2\rfloor$. Choose a class independently
and uniformly for each $1\le n\le M$. For any fixed $1\le m\le N$, exactly
one of the $n$ classes modulo $n$ contains $m$. Thus the coverage $X_m$ is
a sum of independent indicators with probabilities $1/n$. Its mean is
$\mu=H_M=\log x+O(1)$. For $\lambda>0$, independence, $1+u\le e^u$ and
$e^{-\lambda}\le1-\lambda+\lambda^2/2$ give

$$
\mathbb E e^{-\lambda X_m}
=\prod_{n=1}^M\left(1+\frac{e^{-\lambda}-1}{n}\right)
\le e^{\mu(e^{-\lambda}-1)}
\le e^{-\lambda\mu+\lambda^2\mu/2}.
$$

For large $N$ take $t=2\sqrt{\mu\log\log N}$ and $\lambda=t/\mu$.
Markov's inequality gives the Chernoff bound

$$
\Pr(X_m<\mu-t)\le e^{\lambda(\mu-t)}\mathbb E e^{-\lambda X_m}
\le e^{-t^2/(2\mu)}=(\log N)^{-2}.
$$

By linearity of expectation the expected number of $m$ with $X_m<\mu-t$
is at most $N/(\log N)^2$. This needs no independence between the counts
for different $m$. Fix a choice with at most that many exceptions.

**Repair.** Give each exceptional $m$ a disjoint set of
$K=\lfloor(\log N)^2/2\rfloor$ moduli from $M<n\le N$. This uses at most
$KN/(\log N)^2\le N/2\le N-M$ moduli. For each assigned $n$ take
$a_n\equiv m\pmod n$ and choose any remaining classes arbitrarily. Each
exception then satisfies at least $K$ congruences. Since $K>\mu$ for large
$N$, every integer in the range has coverage at least $\mu-t$, giving
$F(x)\ge\log x-O(\sqrt{\log x\log\log x})$.
