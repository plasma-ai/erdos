# Mathematical subject for Problem 1083

Frozen 2026-12-22T03:12:55Z.
The accompanying `verification.md` is `docs/verification.md` as read at that time.

The file `erdos_1083_formalization.tar.gz` contains the tree of
`cadamcat/distinct-distances-lean4` at
`0e56d4c94cd6af4292479c961eb3dff10421ef56`.
The supplied files `Challenge.lean`, `Challenge.json`, `LICENSE` and
`NOTICE` are the corresponding archive members. The toolchain is
`leanprover/lean4:v4.34.1`.
The target in `DistinctDistances/Main.lean` and `Challenge.lean` is
`DistinctDistances.jsp_000900`.

## `wiki/problems/distance_problems/E1083/_index.md`

Excerpt from lines 24-36

**Statement.** Let $d\geq 3$, and let $f_d(n)$ be the minimal $m$ such that
every set of $n$ points in $\mathbb{R}^d$ determines at least $m$ distinct
distances. Estimate $f_d(n)$ - in particular, is it true that

$$
f_d(n)=n^{\frac{2}{d}-o(1)}?
$$

**Formulation.** Read as Bloom's catalog words it, the least $m$ such that every
set of $n$ points in $\mathbb{R}^d$ determines at least $m$ distinct distances
is $0$, since every set meets a smaller threshold; the intended word is maximal.
The page reads $f_d(n)$ as its source does, as the least number of distinct
distances determined by $n$ points of $\mathbb{R}^d$.

## `wiki/problems/distance_problems/E1083/claims/2026_10_06_openai.md`

Excerpt from lines 46-57

Theorem 1.1 states that for every integer $d\ge3$
there is a constant $c_d>0$ such that every set $P\subset\mathbb R^d$ of
$n\ge2$ distinct points determines at least $c_d\,n^{2/d}$ distinct
distances. In the notation of
[[problems/distance_problems/E1083/_index|Problem 1083]] this is
$f_d(n)\gg_d n^{2/d}$; with Erdős's upper bound $f_d(n)\ll_d n^{2/d}$ from
the grid $\{1,\dots,t\}^d$, whose squared distances are integers below
$dt^2$, it gives $f_d(n)=\Theta_d(n^{2/d})$ for every fixed $d\ge3$. The
question whether $f_d(n)=n^{2/d-o(1)}$ is answered yes, in the stronger form
with no $o(1)$ loss, and the estimate the problem asks for is settled up to
the constants $c_d$. No hypothesis is placed on the position, spacing or
concentration of the points.

## `wiki/problems/distance_problems/E1083/claims/2026_10_06_openai.md`

Excerpt from lines 79-83

**Depends on.** The lower bound in
[[../library/distance_problems/openai_2026_higher_dimensional_erdos_distinct_distances_conjecture/theorem_1_1|Theorem 1.1]]
and the grid upper bound. The
[[../library/distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/jsp_000900|Lean statement]]
includes both.

## `library/distance_problems/openai_2026_higher_dimensional_erdos_distinct_distances_conjecture/theorem_1_1.md`

Excerpt from lines 17-25

For a finite set $P\subset\mathbb R^d$ write
$\Delta(P)=\{|p-q|:p,q\in P,\ p\ne q\}$ for its set of distinct positive
distances (p. 1). **Theorem 1.1** (p. 1): "For every integer $d\ge3$,
there is a constant $c_d>0$ such that every finite set
$P\subset\mathbb R^d$ of $n\ge2$ distinct points satisfies
$|\Delta(P)|\ge c_d n^{2/d}$."

The theorem imposes no condition on how the points are placed or how
densely they cluster.

## `library/distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/jsp_000900.md`

Excerpt from lines 19-26

**Statement.** For each integer $d\ge3$ there are real $c,C>0$ depending
only on $d$. For a finite set $P\subset\mathbb R^d$ let $\Delta(P)$ be
the set of distances $|x-y|$ with $x,y\in P$ and $x\ne y$. The development
claims that $|\Delta(P)|\ge c|P|^{2/d}$ whenever $|P|\ge2$ and that for
each integer $n\ge2$ there exists $P$ with $|P|=n$ and
$|\Delta(P)|\le Cn^{2/d}$. The minimum in
[[../wiki/problems/distance_problems/E1083/_index|Problem 1083]] would
therefore have order $n^{2/d}$.
