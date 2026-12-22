# Mathematical subject for Problem 617

Frozen 2026-12-22T03:01:18Z. The verification guide is
`docs/verification.md`.

The selected target is `Erdos617.erdos_617` in `Lean/Erdos617.lean`,
lines 30–34 of H0W4RD-dev/erdos-617-proof at
`609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf`.
The comparison files are `evidence/assets/comparator/Challenge.lean`
and `evidence/assets/comparator/comparator.json` for this source.
The challenge retains the theorem header with a placeholder for its proof.

Source wiki/problems/extremal_graph_theory/E0617/_index.md lines 24–26

**Statement.** Let $r\geq 3$. If the edges of $K_{r^2+1}$ are $r$-coloured then
there exist $r+1$ vertices with at least one colour missing on the edges of the
induced $K_{r+1}$.

Source wiki/problems/extremal_graph_theory/E0617/claims/2026_12_17_howe_huffman_kohlmeyer_kruer.md lines 42–44

**Claim.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer claim
that for every integer $r\ge3$, every coloring of the edges of $K_{r^2+1}$
with $r$ colors has $r+1$ vertices whose induced edges miss a color.

Source library/extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/theorem_1.md lines 18–21

**Theorem 1.** Let $r\ge3$ be an integer, $|V|=r^2+1$ and
$\chi:\binom V2\to\{1,\ldots,r\}$ any map. The authors claim that some
$S\subseteq V$ of size $r+1$ and some $i\in\{1,\ldots,r\}$ satisfy
$\chi(e)\ne i$ for every $e\in\binom S2$.
