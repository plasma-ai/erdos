# Problem 176 · Proportional discrepancy

Frozen 2026-12-22T02:47:39Z.

## Statement and formulation

`wiki/problems/discrepancy/E0176/_index.md`
(T. F. Bloom, [Problem 176](https://www.erdosproblems.com/176),
accessed 2026-09-04).

**Statement.** Let $N(k,\ell)$ be the minimal $N$ such that for any
$f:\{1,\ldots,N\}\to\{-1,1\}$ there must exist a $k$-term arithmetic progression
$P$ such that

$$
\left\lvert \sum_{n\in P}f(n)\right\rvert\geq \ell.
$$

Find good upper bounds for $N(k,\ell)$. Is it true that for any $c>0$ there
exists some $C>1$ such that

$$
N(k,ck)\leq C^k?
$$

What about

$$
N(k,2)\leq C^k
$$

or

$$
N(k,\sqrt{k})\leq C^k?
$$

For positive integers $k,N$ write $[N]=\{1,\ldots,N\}$. A progression in
$[N]$ has integer first term $a\ge1$, integer step $d\ge1$ and last term
$a+(k-1)d\le N$. The length $N$ being minimized is positive. The real
threshold is compared directly with the absolute sum, including equality.
The part `ell_ck` asks whether each fixed admissible real $c>0$ has a
constant $C=C(c)>1$, independent of $k$, bounding $N(k,ck)$ by $C^k$.
The claim below concerns just this part.

No sum of $k$ signs has absolute value above $k$, so $c>1$ gives no such
least $N$. The range in which $N(k,ck)$ exists is $0<c\le1$, by the
finiteness premise below. Erdős, *Mat. Lapok* 14 (1963), p. 32, uses
$|\sum h(a+ud)|\ge\varepsilon l$ on a progression of length $l$ with
$0\le\varepsilon\le1$ and includes the monochromatic endpoint. His
quantity maximizes a guaranteed length. Here the length is prescribed.
The strict condition $\sum_{u=0}^{n-1}g(a+ud)>k$ printed by Erdős and
Graham, *Enseign. Math.* 25 (1979), p. 331, cannot hold at $k=n$.
That variant and the range $0<c<1$ considered separately lie outside the
claim, as do the two smaller thresholds and the general request for bounds.

## Claim

`wiki/problems/discrepancy/E0176/claims/2026_10_06_openai.md`

For every sufficiently large positive integer $k$ one has
$N(k,k)>k^{k/100000}$. Thus $c=1$ refutes the universal assertion, even
if the proposed upper bound is only required for all sufficiently large
$k$. The transfer uses the identity $N(k,k)=W_2(k)$ in the commentary on
Problem 176. The related equality $N(k,k-1)=W_2(k)$ is included.

## Premises

`wiki/problems/additive_combinatorics/E0138/claims/2026_10_06_openai.md`

OpenAI, *Quantitative Superexponential Bounds for van der Waerden
Numbers*, 23 September 2026, §1, p. 1, definition and Theorem 1.1.
The corresponding result page is
`library/additive_combinatorics/`
`openai_2026_quantitative_superexponential_bounds_van_der_waerden_numbers/`
`theorem_1_1.md` (the three path segments concatenate).

For positive integers $r,k$, $W_r(k)$ is the least positive $N$ for
which every function $[N]\to[r]$ is constant on some $k$-term progression
as defined above. A function may omit colors. The finiteness premise is
van der Waerden's theorem, $W_r(k)<\infty$ for every such $r,k$
(§1, p. 1, also the finiteness conclusion of Theorem A.1, p. 22).
The quantitative premise from Problem 138 is that there exists an
absolute integer $K_0$ such that for all integers $k\ge K_0$, $r\ge2$,
with $k$ positive,

$$
W_r(k)>k^{\,k\lfloor\log_2 r\rfloor/100000}.
$$

These are external theorem statements. Only the implication for
discrepancy is under consideration.

## Written deduction

The convention with colorings of the nonnegative integers and progressions
in $[0,N)$ gives the same forcing property. Translate $[N]$ by $-1$,
preserving positive steps and containment. Restricting an infinite
coloring gives a finite one, and every finite coloring extends by any
fixed color on the remaining inputs. The finite and infinite quantifiers
therefore agree for every $N$.

Now specialize to $r=2$ and identify the two colors bijectively with
$-1,1$. For any progression let $u$ count the signs equal to $-1$.
Its sum is $k-2u$. The absolute value is $k$ precisely when $u=0$ or
$u=k$. In all other cases it is at most $k-2$. Consequently, for each
$N$ the property that every signing has a progression reaching threshold
$k$ is equivalent to the property defining $W_2(k)$. Threshold $k-1$
gives the same equivalence, including $k=1$ where every singleton works.
The sets of successful lengths coincide and are nonempty by finiteness,
so their minima are equal. A monochromatic progression also reaches
$ck$ for each $0<c\le1$, giving existence throughout that range.

Since $\lfloor\log_2 2\rfloor=1$, the quantitative premise gives
$N(k,k)=W_2(k)>k^{k/100000}$ for $k\ge\max(1,K_0)$. Given any fixed
$C>1$, every such integer $k>C^{100000}$ satisfies
$k^{k/100000}=(k^{1/100000})^k>C^k$. Thus no choice of $C$ works even
eventually at the admissible value $c=1$.
