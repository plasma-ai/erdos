# Problem 1156 and the lower probability window

## Problem

The subject was frozen on 22 December 2026 at 08:44:00 UTC. For the exact
wording of [Problem 1156](../../../../_index.md), take
`wiki/problems/graph_coloring/E1156/_index.md` from **Statement.** up to
but excluding **Status.** at that time. The extract included the repeated
word in the first question. The formulation and the rest of the subject
below retain the text supplied to the reviewer. The [reading map](references.md)
identifies the review contract, source versions and exclusions.

For $G_n\sim G(n,1/2)$, can deterministic sets $S_n$ of at most $C$
values, for one constant $C$, satisfy
$\Pr(\chi(G_n)\in S_n)\to1$? For $\omega(n)\to\infty$ sufficiently
slowly, does every deterministic $f$ satisfy
$\Pr(|\chi(G_n)-f(n)|<\omega(n))<1/2$ for all sufficiently large $n$?

**Formulation.** The first question allows any $C$ values, including widely
separated ones. The formulation in the 1992 appendix to Alon and Spencer's
*The Probabilistic Method*, as quoted by Heckel [He21], concerns intervals
of bounded length. The second question requires the strict probability
bound at every sufficiently large $n$.

## Claim

Theorem 1 (B), [Hexagon 2612.04864v1](https://hexagonmath.org/pdf/2612.04864v1#page=1),
20 December 2026. For each sufficiently large integer $n$, let $G_n$ be
the simple graph on $[n]$ with each unordered pair of distinct vertices
present independently with probability $1/2$. Let $\chi_n=\chi(G_n)$ be
the minimum number of colors in a proper vertex coloring. Set

$$
\begin{gathered}
\alpha_0=2\log_2 n-2\log_2\log_2 n+2\log_2(e/2)+1,\qquad
a=\lfloor\alpha_0\rfloor,\\
\mu_j=\binom nj2^{-\binom j2},\qquad
\theta=\log_n\mu_a,\qquad
\lambda(n)=\tfrac12\max\{\theta,1-\theta\}.
\end{gathered}
$$

The assertion under review is that for every fixed $\epsilon>0$,

$$
q_n(\epsilon)=\sup_{x\in\mathbb R}
 \Pr\{\chi_n\in[x,x+n^{\lambda(n)-\epsilon}]\}
 \longrightarrow 0 \quad(n\longrightarrow\infty).
$$

The supremum is over deterministic real endpoints, separately at every
order. The limit concerns the entire sequence of orders. The source uses
natural logarithms unless it specifies the base. The graph and the
minimum are unrestricted by any auxiliary cap on the sizes of the classes.

## Direct application to the two questions

These deductions from (B) are part of the subject. They are separate from
the paper's own text.

1. For any fixed positive integer $C$, any deterministic $S_n\subseteq
   \mathbb Z$ with $|S_n|\le C$ and any fixed $\epsilon>0$, each atom at
   $s\in S_n$ lies in the interval of (B) starting at $s$. Thus
   $\Pr(\chi_n\in S_n)\le Cq_n(\epsilon)\to0$, uniformly over such sets.
   No such $C$ allows concentration with probability tending to one.
2. Fix $0<d<1/4$ and $0<\epsilon<1/4-d$. For every $n$ where the formula
   is defined, $\lambda(n)\ge1/4$. Consequently, for all large $n$,
   $2n^d\le n^{\lambda(n)-\epsilon}$. For every deterministic positive
   $\omega(n)\to\infty$ eventually at most $n^d$, and any deterministic
   real function $f(n)$, take $x=f(n)-\omega(n)$. Then
   $\Pr(|\chi_n-f(n)|<\omega(n))\le q_n(\epsilon)\to0$. In particular
   the probability is strictly below $1/2$ for every sufficiently large
   order, uniformly over centers. The same containment holds for the
   closed interval of radius $n^d$ centered at any real number.

## Written proof

The print controls symbols and local equation numbers. Use §4 on p. 6
with the definitions on pp. 1–4, the calculation in §5.1, the planting
estimate in §5.3, and the notation on p. 9. The following locators describe
the proof supplied for (B).

- For a limit $\delta$ of $\{\alpha_0\}$ with $0<\delta\le1/3$, see
  I–IV, pp. 10–24, especially III (5) and IV §§4–5. The comparison in
  VIII (1) uses the calculations in V–VIII, pp. 25–58. The transition at
  $1/3$ uses both sizes of classes.
- At $\delta=0$ or $1$, see the local convention for $b$ in VIII §1,
  the root comparison, VIII §6 and XII, pp. 74–75.
- For $1/3<\delta<1$, see IX–XI, pp. 59–73. The applications in §4 and
  IV §5 cite X (4) above $1/2$ and XI (15) up to and including $1/2$.
- Parts XIII–XV, pp. 76–79, concern replacement, the hazard estimate
  in VII (5) and the distribution used during repair. References are on
  p. 80. The proof also includes the passage from phase subsequences to
  (B) with the order-dependent exponent.

The subject includes all same-paper deductions essential to (B) and both
applications. The separate upper window (A), priority, formal proofs and
unrelated conclusions are outside this subject. The normal approximations
are in scope wherever used to deduce (B).
