---
name: extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/verify/statement_fidelity/report
title: "Problem 617 statement fidelity"
desc: |
  Review for Problem 617. The standalone challenge states the full question
  for every integer r at least three.
created: 2026-12-22T05:39:21Z
updated: 2026-12-22T05:39:21Z
---

# Problem 617 statement fidelity

***

## Subject

An independent reviewer (GPT-6) examined the extraction frozen at
2026-12-22 03:01:18 UTC on 2026-12-22 at 03:04:58 UTC. The question is
whether the type of `Erdos617.erdos_617` in the standalone challenge is
equivalent to Theorem 1 and the claim, and whether it covers the full
problem. The convention is a simple complete graph with an arbitrary map
from unordered pairs of distinct vertices to a palette of size $r$.

The frozen mathematical excerpts are

- `wiki/problems/extremal_graph_theory/E0617/_index.md`, Statement, lines 24–26.
- `wiki/problems/extremal_graph_theory/E0617/claims/2026_12_17_howe_huffman_kohlmeyer_kruer.md`,
  Claim, lines 42–44.
- `library/extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/theorem_1.md`,
  Theorem 1, lines 18–21.

Under that library directory, the comparison inputs are
`evidence/assets/comparator/Challenge.lean`, module `Challenge`, lines 25–29,
and `evidence/assets/comparator/comparator.json`. The configuration selects
only `Erdos617.erdos_617` in solution module `Erdos617`. The extraction
identifies the source header as `Lean/Erdos617.lean`, lines 30–34, in the
external repository and revision named in the challenge's provenance comment.

## Independence

I had a fresh, isolated review context and no role in writing the claim,
challenge or proof. The allowed and actual reading was the supplied
`subject.md` containing the excerpts above, the guide `verification.md`
(`docs/verification.md`), `Challenge.lean` and `comparator.json`. I used
the frozen text throughout. I saw no author deliberations, other reviews,
outside searches or excluded communications.

## Restatement

For each natural number $r\ge3$, each finite vertex type with decidable
equality and exactly $r^2+1$ elements, and every assignment of one of $r$
labels to each unordered pair allowing repetitions, there are a set of
exactly $r+1$ vertices and a single label avoided by every pair of distinct
vertices in that set.

## Attempts to separate the statements

**Diagonals and orientation.** The strongest possible discrepancy is that
`Sym2 V` includes repeated vertices. For $r=3$, a four-vertex set could
have only label 0 on its six edges but labels 1 and 2 on its diagonals.
Counting those diagonals would destroy this witness. The guard $u\ne v$
excludes them all. Moreover $s(u,v)=s(v,u)$, so the two orders test the
same value. Each edge of the induced complete graph is tested, and no
other pair can constrain the witness.

In one direction, give an arbitrary ordinary edge coloring labels in
`Fin r` by subtracting one. Extend it to the diagonal with label 0, which
exists since $r\ge3$. A challenge witness gives the same set and the
missing color $k+1$ in Theorem 1. Conversely, restrict any challenge
coloring to distinct pairs and add one to each label. A Theorem 1 witness
gives a finite set and label $i-1$ satisfying the challenge for every
choice of the diagonal values. Thus even a witness chosen using the
diagonals works after restriction.

**Parameters and vertex representation.** The bound includes 3 and
excludes precisely the smaller integers. Both cardinalities are equalities.
At $r=3$ they require ten vertices and a four-element subset. For general
$r$, any vertex set of size $r^2+1$ can be labeled bijectively by
`Fin (r^2 + 1)`, which has the required finite enumeration and decidable
equality. Transporting edges and the witness along this bijection preserves
distinctness and cardinality. Hence the universe and instance arguments
exclude no graph. A `Finset` cannot count a vertex twice.

**Coloring and witness quantifiers.** Theorem 1 permits any map, as does
the challenge. Neither requires properness, balance or surjectivity.
Even if “$r$-coloured” required all colors to occur, an unused color
would work on any $r+1$ vertices since $r^2+1\ge r+1$. Both witnesses
follow the coloring, and the color precedes both vertex quantifiers.
For example, a four-vertex set using three colors on a triangle would
pass a per-edge choice of missing color when $r=3$, but cannot pass this
test. The existential color allows more than one missing color.

## Verdict and limits

**Full statement equivalence.** The attempted separations fail. The
challenge expresses all of Theorem 1, the quoted claim and the entire
Problem 617 Statement. No auxiliary mathematical result or computational
premise is needed for these translations.

This focused finding assumes the supplied extracts and the standard
Mathlib meanings of the types and notation. The challenge contains a
proof placeholder. I did not inspect the external source, check the
proof, build the modules, run Comparator or verify kernel replay.
Applying this finding to the external proof requires a separate check of
its type and the definitions it uses against the challenge. This report
confers no grade, acceptance or tier.
