# Problem 611

Frozen 2026-12-22 02:23 UTC.

PALOMAR-2026-12-19-000234-v1, dumbjack/erdos-611-lean at 563c80cd4ec330899ac49ba37cbb9074377b61e9.
Member `src/JSP496/Challenge.lean`. Targets JSP496.R01_neg, JSP496.R01_strong, JSP496.R02_theta, JSP496.erdos_611_all_targets.

# wiki/problems/extremal_graph_theory/E0611/_index.md

**Statement.** For a graph $G$ let $\tau(G)$ denote the minimal number of
vertices that include at least one from each maximal clique of $G$ (sometimes
called the clique transversal number).

Is it true that if all maximal cliques in $G$ have at least $cn$ vertices then
$\tau(G)=o_c(n)$?

Similarly, estimate for $c>0$ the minimal $k_c(n)$ such that if every maximal
clique in $G$ has at least $k_c(n)$ vertices then $\tau(G)<(1-c)n$.

**Formulation.** The erdosproblems.com wording as accessed 2026-09-19 (no
last-edited date shown). A maximal clique is what the 1992 paper calls a clique,
"a complete subgraph maximal under inclusion and having at least two vertices"
(p. 279); under the hypotheses here every maximal clique has at least two
vertices anyway, so $\tau(G)$ is the paper's $\tau_C(G)$, and $n$ is the number
of vertices. There are two questions, both specializations of the paper's
Problem 2, quoted from [EGT92], p. 280: "Suppose that each clique of $G$ has at
least $k=k(n)$ vertices. Which value of $k(n)$ insures that $\tau_C(G)$ is less
than $n-cn$ (for some absolute constant $c$), or is $o(n)$ or $O(n^\alpha)$ for
a given $\alpha$, $0<\alpha<1$?" The first asks the $o(n)$ clause at $k(n)=cn$
for a fixed $c>0$ (whether $\tau(G)\le\varepsilon n$ for every $\varepsilon>0$
once $n$ is large in terms of $c$ and $\varepsilon$); the second asks for the
least $k$ such that cliques of at least $k$ vertices force $\tau(G)<(1-c)n$, the
$n-cn$ clause, as a function of $n$ for fixed $c$. The graphs problem collection
page erdosproblems.com links states the first question in the same words with
Erdős's 1994 collection as its source.

# wiki/problems/extremal_graph_theory/E0611/claims/2026_12_11_davis.md

**Claim.** For every $0<c<1$, Cinna Davis claims that there is a
$\delta>0$ such that for every sufficiently large $n$ some $n$-vertex
graph has every maximal clique of size at least $cn$ and
$\tau(G)\ge\delta n$. This would disprove the first assertion of
[[problems/extremal_graph_theory/E0611/_index|Problem 611]]. For the second
question Davis claims $k_c(n)=\Theta_c(n)$ for each fixed $0<c<1$.
Different examples would give $\tau(G)>(1-c)n$ while every maximal clique
has size at least $\epsilon_c n$ for some $\epsilon_c>0$. The sharp
constant is left open.

# library/extremal_graph_theory/hong_2026_erdos_611_lean/erdos_611_all_targets.md

**Statement.** Let $q$ be the minimum size of an inclusion-maximal clique
and $T$ the fewest vertices meeting all maximal cliques of size at least
two. The graphs below are simple graphs on $\mathrm{Fin}\,n$. The theorem
asserts all three of the following.

- It is false that for every $c,\epsilon>0$, for all sufficiently large
  $n$, every graph with $q\ge cn$ satisfies $T\le\epsilon n$.
- For every $0<c<1$ there exists $\delta>0$ such that for each sufficiently
  large $n$ some graph satisfies $q\ge cn$ and $T\ge\delta n$.
- For each fixed $0<c<1$, the infimum of natural numbers $k$ for which
  $q\ge k$ implies $T<(1-c)n$ for every such graph is $\Theta_c(n)$.
