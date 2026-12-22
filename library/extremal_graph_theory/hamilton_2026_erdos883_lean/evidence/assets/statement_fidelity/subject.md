# Mathematical subject for Problem 883

Frozen 2026-12-22T03:54:18Z.
The review contract was `docs/verification.md`
as read on that date.

The source tree in `evidence/assets/erdos_883_formalization.tar.gz` is
`hamiltoneyeinc/erdos883-lean` at
`7309ba560c2096927bc793d872201b6924f1f811`.
Its toolchain is `leanprover/lean4:v4.33.1`. The project root holds
`lean-toolchain`, `lake-manifest.json` and `lakefile.toml`.
The selected declarations in `Erdos883/Main.lean` are

- `Erdos883.erdos_883.parts.i` (lines 45–50)
- `Erdos883.erdos_883.parts.ii` (lines 54–59)

The comparison files for the source card are
`evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`.
The configured solution module is `Erdos883.Main`.

Source `wiki/problems/extremal_graph_theory/E0883/_index.md` lines 30–69

**Statement.** For $A\subseteq \{1,\ldots,n\}$ let $G(A)$ be the graph with
vertex set $A$, where two integers are joined by an edge if they are coprime.

Is it true that if

$$
\lvert A\rvert >\lfloor\tfrac{n}{2}\rfloor+\lfloor\tfrac{n}{3}\rfloor-\lfloor\tfrac{n}{6}\rfloor
$$

then $G(A)$ contains all odd cycles of length $\leq \frac{n}{3}+1$?

Is it true that, for every $\ell\geq 1$, if $n$ is sufficiently large and

$$
\lvert A\rvert >\lfloor\tfrac{n}{2}\rfloor+\lfloor\tfrac{n}{3}\rfloor-\lfloor\tfrac{n}{6}\rfloor
$$

then $G(A)$ must contain a complete $(1,\ell,\ell)$ triparite graph on $2\ell+1$
vertices?

**Statement (modified).** For $A\subseteq \{1,\ldots,n\}$ let $G(A)$ be the
graph with vertex set $A$, where two integers are joined by an edge if they are
coprime.

Is it true that if $n$ is sufficiently large and

$$
\lvert A\rvert >\lfloor\tfrac{n}{2}\rfloor+\lfloor\tfrac{n}{3}\rfloor-\lfloor\tfrac{n}{6}\rfloor
$$

then $G(A)$ contains all odd cycles of length $\leq \frac{n}{3}+1$?

Is it true that, for every $\ell\geq 1$, if $n$ is sufficiently large and

$$
\lvert A\rvert >\lfloor\tfrac{n}{2}\rfloor+\lfloor\tfrac{n}{3}\rfloor-\lfloor\tfrac{n}{6}\rfloor
$$

then $G(A)$ must contain a complete $(1,\ell,\ell)$ triparite graph on $2\ell+1$
vertices?

Source `wiki/problems/extremal_graph_theory/E0883/_index.md` lines 83–85

**Formulation.** The two questions are the problem's parts, `odd_cycles` and
`tripartite`. The erdosproblems.com wording of the first question has no
sufficiently-large quantifier, and the modified Statement adds one.

Source `wiki/problems/extremal_graph_theory/E0883/claims/2026_10_12_jentges.md` lines 34–38

**Claim.** Cecil Jentges claims that for every integer $n\ge1$ and
$A\subseteq\{1,\ldots,n\}$ with
$|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor$,
$G(A)$ contains every odd cycle of length from $3$ through
$\lfloor n/3\rfloor+1$.

Source `wiki/problems/extremal_graph_theory/E0883/claims/1999_05_01_sarkozy.md` lines 45–49

for every $\ell\ge1$ there is $n_0(\ell)$ such that for $n\ge n_0(\ell)$
and every $A\subseteq\{1,\ldots,n\}$ with
$|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor$, the coprime
graph $G(A)$ contains a complete tripartite graph $K(1,\ell,\ell)$ on $2\ell+1$
vertices.

Source `library/extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_i.md` lines 18–22

**Statement.** The file states that for every natural number $n$ and every
$A\subseteq\{1,\ldots,n\}$ with
$|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor$,
the coprime graph induced on $A$ has a simple cycle of length $L$ for
each odd $3\le L\le\lfloor n/3\rfloor+1$.

Source `library/extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_ii.md` lines 18–21

**Statement.** The file states that for each integer $\ell\ge1$ and all
sufficiently large $n$ depending on $\ell$, if $A\subseteq\{1,\ldots,n\}$ has
$|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor$, then its
coprime graph contains $K(1,\ell,\ell)$ as a subgraph.
