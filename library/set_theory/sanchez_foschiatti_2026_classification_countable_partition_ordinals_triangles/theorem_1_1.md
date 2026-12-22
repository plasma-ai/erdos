---
name: set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/theorem_1_1
title: Theorem 1.1 on countable partition ordinals for triangles
desc: |
  The Lean proof classifies the countable exponents, with the three-term
  case holding exactly when each summand is one or an epsilon number.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T10:47:48Z
---

***

**Source.** The
[[set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/_index|15 December 2026 draft and standalone Lean port]].
Theorem 1.1 is in `english/partition-ordinals.tex`, §1. The original
Lean project states `Erdos592.erdos_592` in `lean/nucleo/Nucleo592.lean`.
The verified version is the port's `Solution.lean`, lines 30–35, under
the same name. In `Challenge.lean`, lines 37–43 define the partition
relation, lines 52–58 the answer and lines 62–64 the target.

**Statement.** For countable $\beta$, $\omega^\beta\to(\omega^\beta,3)^2$
holds precisely in the following cases.

- $\beta\le 2$.
- $\beta=\omega^\gamma$ and $\gamma$ has one or two terms in expanded
  Cantor normal form.
- $\beta=\omega^\gamma$ and $\gamma$ has three such terms, each equal to
  $1$ or to some $\varepsilon$ with $\omega^\varepsilon=\varepsilon$.

The terms are powers of $\omega$ in nonincreasing order, repeated according
to their coefficients. The Lean definition lists $0$ and $2$ explicitly
and includes $\beta=1$ via the empty sum $\gamma=0$. It checks the
exponents of the three terms for zero or a fixed point. This gives the
same test since $\omega^\xi=1$ exactly for $\xi=0$, and strict increase gives
$\omega^{\omega^\xi}=\omega^\xi$ exactly when $\omega^\xi=\xi$.

**Proof pointer.** Sections 2–3 of the draft use interlacing and the order
of branching points to force a blue edge in every full copy without a blue
triangle when one exponent satisfies $0<\xi<\omega^\xi$. Sections 4–10
use finite records to coordinate three plays and extract a red copy in
the remaining three-term cases. The bound of 15 on coordination cost
in §4 is the subject of the certificate argument in §11.

In the port, `Ordinal592/Necesidad.lean` combines the exclusions.
`Ordinal592/UCompleto.lean` supplies the bound of 15 for odd ternary
words. In `Solution.lean` the proof applies `Particion592.Universos.de_potencia`
from `Ordinal592/CambiarUniverso.lean` with this bound. The build
regenerated 1,821 files of certificate data. Lean elaborators used the
data to construct proofs checked by the kernel. Optimality of the bound
lies outside this theorem.

**Read status.** Proof verified for the port's classification in Lean
on 22 December 2026 UTC. Comparator accepted the solution and the
[[set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/evidence/verify/replay_receipt|kernel replay]]
checked the entire proof closure. The independent
[[set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/evidence/verify/statement_fidelity/report|statement review]]
and its [[set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/evidence/verify/statement_fidelity/grade|grade]]
cover both implications and the application below.

Claims checked on 20 December 2026 against the original TeX, the Lean
answer and theorem and the predicate printed in `teorema.txt`. The proof
outline and finite lemma were read. The verification of the port does
not cover the manuscript, original Lean proof or original certificates.

## Bears on

- [[../wiki/problems/set_theory/E0592/_index|Problem 592]] uses
  $\alpha=\omega^\beta$ with the printed exponent corrected. Complementary
  simple graphs give exactly the red-blue colorings of pairs from $\alpha$.
  For each listed exponent every such coloring gives a red clique of
  inherited order type $\alpha$ or a blue clique of cardinality three.
  For any countable exponent outside the list there is a coloring with
  neither witness. This answers the whole ordinal question.
