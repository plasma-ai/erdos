# Problem 610

Frozen on 22 December 2026 at 04:22:45 UTC. The review concerns the
written proof, using two external results at statement depth. No native
claim or formalization is part of the proof under review.

## wiki/problems/extremal_graph_theory/E0610/_index.md

**Statement.** For a graph $G$ let $\tau(G)$ denote the minimal number of
vertices that include at least one from each maximal clique of $G$ (aside from
isolated vertices). This is sometimes called the clique transversal number.

Estimate $\tau(G)$. In particular, is it true that if $G$ has $n$ vertices then

$$
\tau(G) \leq n-\omega(n)\sqrt{n}
$$

for some $\omega(n)\to \infty$, or even

$$
\tau(G) \leq n-c\sqrt{n\log n}
$$

for some absolute constant $c>0$?

## wiki/problems/extremal_graph_theory/E0610/claims/2026_04_21_przemek_chojecki.md

**Claim.** $T(n)=n-\Theta(\sqrt{n\log n})$, where
$T(n)=\max\{\tau(G):|V(G)|=n\}$ is the largest clique transversal number of
a graph on $n$ vertices, so both displayed questions of
[[problems/extremal_graph_theory/E0610/_index|Problem 610]] have the answer
yes.

## Written proof and premises

- `note.pdf` denotes all four pages of
  [*A note on the clique-transversal number*](https://www.ulam.ai/research/erdos610.pdf),
  21 April 2026, retrieved on 22 December 2026. The note has no byline
  or version number. The subject includes both bounds in Theorem 1,
  their domains and both answers to the problem.
- `joret.pdf` denotes pp. 2–3 of Joret, Micek, Reed and Smid,
  [*Tight bounds on the clique chromatic number*](https://arxiv.org/abs/2006.11353v1).
  Theorem 3 of the note uses the definition on p. 2 and Corollary 2
  on p. 3. They give the claimed bound $O(\sqrt{n/\log n})$ on the
  number of colors needed to avoid a monochromatic inclusion-maximal
  clique of size at least two in any graph on $n$ vertices.
- `kim.pdf` denotes pp. 1–2 of J. H. Kim's
  [typescript](../../../../../../../../library/ramsey_theory/kim_1995_ramsey_number_has_order_magnitude/_index.md),
  *The Ramsey Number $R(3,t)$ has Order of Magnitude $t^2/\log t$*.
  Theorem 1.1 gives triangle-free graphs with independence number
  at most $9\sqrt{n\log n}$ for each sufficiently large $n$. The
  consequence following Corollary 1.2 gives the lower bound
  $(1-o(1))t^2/(162\log t)$ for $R(3,t)$. The subject includes
  the conversion to graphs of the required order in Theorem 6 of the
  note.
