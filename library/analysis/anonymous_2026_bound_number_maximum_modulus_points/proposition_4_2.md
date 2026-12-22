---
name: analysis/anonymous_2026_bound_number_maximum_modulus_points/proposition_4_2
title: "Proposition 4.2 on the total fiber bound"
desc: |
  Off a locally finite set on the image curve, the map sending a pair to its
  product and common logarithmic derivative has at most $2k$ preimages in
  total.
created: 2026-12-22T04:37:16Z
updated: 2026-12-22T04:37:16Z
---

***

**Source.** Anonymous, [[analysis/anonymous_2026_bound_number_maximum_modulus_points/_index|Zenodo v6]],
§4, pp. 4–5, (4.1)–(4.4), Lemma 4.1 and Proposition 4.2.

**Statement.** Use the notation of
[[analysis/anonymous_2026_bound_number_maximum_modulus_points/lemma_3_1|Lemma 3.1]] and let $k$
be the gap between the first two nonzero Taylor exponents of $f$.
Restrict the curve to $zw\ne0$ and finite $A(z)=B(w)\ne m$.
Then $\Phi(z,w)=(zw,A(z))$ has closed analytic image $\Gamma$
in $\mathbb C^*\times(\mathbb C\setminus\{m\})$. Off a locally
finite subset of $\Gamma$, every fiber has size at most $2k$.

**Proof.** A compact subset of the target keeps the product away
from zero and the common value bounded and separated from $m$.
Neither coordinate can tend to zero or a pole. Escape to infinity
would send the other coordinate to zero. This gives properness,
and the discrete levels of $A$ give finite fibers.

The proper mapping and normalization theorems in
[Demailly](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf),
Chapter II, (7.7), (7.9), (7.12), (8.1) and (8.8), apply to the
reduced curves and their closed components. Remove the singular
points of the image and images of the source singularities and
ramification points. Properness makes this set locally finite.
Each remaining image component is connected by normalization and
deletion of a locally finite set. The whole preimage gives a finite
covering there, including all sheets with coincident images.

Lemma 3.1 puts small products on every image component. If
$0<|zw|<\eta^2$, at least one coordinate has modulus below $\eta$.
For sufficiently small $\eta$, the local degrees at zero of $A-m$
and $B-m$ are both $k$. Either coordinate fixes the other at fixed
product, giving at most $2k$ pairs in all. Constancy of the covering
degree extends the bound.

**Bears on.** [[analysis/anonymous_2026_bound_number_maximum_modulus_points/theorem_1_1|Theorem 1.1]]
uses this count for [[../wiki/problems/analysis/E1117/_index|Problem 1117]].

**Read status.** Proof verified in the
[[../wiki/problems/analysis/E1117/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/analysis/E1117/claims/evidence/verify/whole_claim/grade|grade]].
The external normalization and mapping results were used at
statement level.
