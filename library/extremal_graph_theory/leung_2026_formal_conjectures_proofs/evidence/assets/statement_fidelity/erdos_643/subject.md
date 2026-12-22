# Mathematical subject for Problem 643

Frozen 2026-12-22 00:32 UTC.

Registry PALOMAR-2026-12-03-000039-v1, member `erdos-643-parts-i/Challenge.lean`.
Targets `Erdos643.erdos_643.parts.i`.

# wiki/problems/set_systems/E0643/_index.md

**Statement.** Let $f(n;t)$ be minimal such that if a $t$-uniform hypergraph on
$n$ vertices contains at least $f(n;t)$ edges then there must be four edges
$A,B,C,D$ such that

$$
A\cup B= C\cup D
$$

and

$$
A\cap B=C\cap D=\emptyset.
$$

Estimate $f(n;t)$ - in particular, is it true that for $t\geq 3$

$$
f(n;t)=(1+o(1))\binom{n}{t-1}?
$$

# wiki/problems/set_systems/E0643/claims/2026_09_29_huang_ma_yang.md

**Claim.** Theorem 1.2 of Hao Huang, Jie Ma and Tianchi Yang, *Extremal
hypergraphs without generalized 4-cycles* (arXiv:2609.37744v1), states: for
every fixed $r\ge4$ and all sufficiently large $n$,
$f_r(n)=\binom{n-1}{r-1}+\lfloor(n-1)/r\rfloor$, where $f_r(n)$ is the largest
number of edges of an $n$-vertex $r$-uniform hypergraph with no generalized
4-cycle, four distinct edges $A,B,C,D$ with $A\cup B=C\cup D$ and
$A\cap B=C\cap D=\emptyset$. The theorem also determines the extremal
hypergraphs: each is isomorphic to the paper's construction (C1), the full
star at one vertex together with a maximum matching of $r$-sets among the
other $n-1$ vertices, or, when $r$ divides $n$, to (C2), the same hypergraph
with one matching edge shifted by one vertex. The paper calls the statement
the Erdős–Füredi conjecture (its Conjecture 1.1), after Füredi's 1984
conjecture that Füredi's lower bound is sharp for $r\ge4$, which
erdosproblems.com records. The $f(n;t)$ of
[[problems/set_systems/E0643/_index|Problem 643]] is the least edge count that
forces such four edges, so $f(n;t)=f_t(n)+1$, and for fixed $t\ge3$ the identity
$\binom{n-1}{t-1}=\frac{n-t+1}{n}\binom{n}{t-1}$ with
$\lfloor(n-1)/t\rfloor=O(n)$ gives $f(n;t)=(1+o(1))\binom{n}{t-1}$ for every
fixed $t\ge4$, the problem's question answered yes for those $t$, with the exact
value for large $n$. The case $t=3$ is not covered: the paper's Section 7 says
that several steps of the argument need $r\ge4$ and leaves the 3-uniform case of
Conjecture 1.1 open.

# library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_643.md

**Statement.** For an $n$-vertex $t$-uniform hypergraph let $f(n;t)$
be one more than the largest number of edges possible without four
distinct edges $A,B,C,D$ with $A\cap B=C\cap D=\emptyset$ and
$A\cup B=C\cup D$. For each fixed positive integer $t$ the theorem states

$$
f(n;t)\sim
\begin{cases}
n & t=1,\\
n^{3/2}/2 & t=2,\\
\binom n{t-1} & t\ge3
\end{cases}
\qquad(n\to\infty).
$$
