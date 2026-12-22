# Mathematical subject for Problem 738

Frozen 2026-12-22 00:48 UTC.

Registry PALOMAR-2026-12-16-000053-v1, RaphaelSteiner21/gyarfas-sumner at 403d60e417e1c7c0c7c25b18bb2e7962ab4c2104, archive member Challenge.lean.
Target GS.gyarfas_sumner.

# wiki/problems/graph_coloring/E0738/_index.md

**Statement.** If $G$ has infinite chromatic number and is triangle-free
(contains no $K_3$) then must $G$ contain every tree as an induced subgraph?

# wiki/problems/graph_coloring/E0738/claims/2026_12_16_hodor_illingworth_micek_steiner.md

**Claim.** Hodor, Illingworth, Micek and Steiner claim that for every
finite tree $T$ and positive integer $k$, finite graphs of clique number
at most $k$ omitting $T$ as an induced subgraph have bounded chromatic
number. Taking $k=2$ and applying coloring compactness gives a positive
answer to [[problems/graph_coloring/E0738/_index|Problem 738]] for finite trees.

# library/graph_coloring/hodor_et_al_2026_proof_gyarfas_sumner_conjecture/gyarfas_sumner.md

**Statement.** For every finite tree $T$ and positive integer $k$ there
is a natural number $c$ such that any finite simple graph $G$ with
$\omega(G)\le k$ and no induced copy of $T$ is $c$-colorable.
