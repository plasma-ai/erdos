---
name: research/leads/congruent_triangle_counts/evidence
title: Evidence
desc: |
  Checks of the row formulas and short Group-1 edge arithmetic, exact
  verification of the 224-tile seam counterexample, and regeneration of
  two reflected partial collars. Formula angles use numerical checks;
  witness geometry and edge relations use exact rational arithmetic.
tags: []
sources: []
created: 2026-10-22T19:35:06Z
updated: 2026-11-29T01:44:01Z
---

# Evidence

[[research/leads/congruent_triangle_counts/_index|..]]

***

The [entry point](main.py) checks the side triples and count forms of
[the row ledger](../row_ledger.md), the finite arithmetic supporting
[the inflation theorem](../inflation_boundary.md), and the positive
witnesses used in [the structural post-mortems](../structural_postmortems.md).
Run from the repository root:

```sh
uv run --no-sync python wiki/research/leads/congruent_triangle_counts/evidence/main.py
```

It needs only the standard library and the root `tools` package, and runs in
under a minute. For every Group-1 tile with $f\le12$, every double-angle tile
with $v\le20$, and every primitive tile with an angle $2\pi/3$ or $\pi/3$ and
short sides at most $80$, it checks that each target triple is a
nondegenerate triangle whose area is the stated count times the tile area,
by the exact integer identity between Heron products, and that its angles
are the stated combinations of the tile angles, in double precision with
tolerance $10^{-9}$ radians. The angle check corroborates the closed forms
quoted from the sources; it is not a proof.

The additional checks exhaust all nonnegative decompositions of $ja$,
$jb$ and $jc$ for every coprime $0<e<f\le20$ and $1\le j<f$, together
with the wall-scale controls described in the code. These are bounded
tests of the short-length lemmas; their uniform proofs remain analytic.

The retained [224-tile witness](assets/w224.txt) holds the data rows of
Bonfioli's file, under CC BY 4.0, as
[its attribution](assets/ATTRIBUTION.txt) records. It is checked completely
using the rational quadratic form $X^2+2Y^2$: all tile metrics,
containment, pairwise disjoint interiors, total area and oriented
boundary. Its vertex inventory has one $\beta+3\gamma$ fan. All
collinear whole-edge runs are then inspected, including subchains, to
verify that there is no pure $b/c$ seam. A genuine length-$45$ pure
$b/c$ seam is a positive control for the detector, and a perturbed tile
is a negative control for the metric check. The coordinate data's source
is given in the post-mortem; no network access is needed for replay.

The reflected partial collars at $(e,f,k,M)=(3,7,7,4)$ and $(4,9,9,5)$
are generated from their formulas. Their congruence, containment,
nonoverlap, ordinary exterior words and exact complementary hole
boundaries are checked. The holes have $16$ and $36$ tile areas. They
are not filled by this program; neither a tiling nor a nonexistence
certificate for them is claimed.

These checks do not verify the infinite boundary theorem, establish the
completeness of the thirteen-row classification, or decide any open
scale. They are author checks, not independent review. A failure exits
nonzero, including when Python assertions are disabled.
