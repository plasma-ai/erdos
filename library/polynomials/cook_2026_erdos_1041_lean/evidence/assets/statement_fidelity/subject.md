# Mathematical subject for Problem 1041

Frozen 2026-12-22T05:04:32Z.
The review contract was `docs/verification.md` on that date.

The source card path is `library/polynomials/cook_2026_erdos_1041_lean`.
The selected archive is `evidence/assets/erdos_1041_formalization.tar.gz`
from `wcook04/plectis-erdos` at `0ee31b3a99ef93d2b679a427b474b23710597bad`.
The project uses `leanprover/lean4:v4.29.1` and Mathlib
`5e932f97dd25535344f80f9dd8da3aab83df0fe6`.
The comparison inputs are `evidence/assets/comparator/Challenge.lean`
and `evidence/assets/comparator/comparator.json` under that card.
The modules are `Challenge` and `Solution`. The solution imports
`ErdosProblems.Erdos1041.Counterexample.HausdorffLength`.

- `Erdos1041.Counterexample.erdos1041_counterexample` from `lean/ErdosProblems/Erdos1041/Counterexample/Assembly.lean` lines 319–326
- `Erdos1041.Counterexample.erdos1041_counterexample_hausdorff` from `lean/ErdosProblems/Erdos1041/Counterexample/HausdorffLength.lean` lines 283–286
- `Erdos1041.Counterexample.erdos1041_hausdorff_answer_false` from `lean/ErdosProblems/Erdos1041/Counterexample/HausdorffLength.lean` lines 449–453

Source `wiki/problems/polynomials/E1041/_index.md` lines 25–34

**Statement.** Let $f(z)=\prod_{i=1}^n(z-z_i)\in \mathbb{C}[z]$ with $\lvert
z_i\rvert < 1$ for all $i$.

Must there always exist a path of length less than $2$ in

$$
\{z: \lvert f(z)\rvert < 1\}
$$

which connects two of the roots of $f$?

Source `wiki/problems/polynomials/E1041/_index.md` lines 77–79

The formal-conjectures statement measures a path's length by one-dimensional
Hausdorff measure and, following a remark made on the formal-conjectures project
in December 2025, counts a repeated root as joined by the zero-length path.

Source `library/polynomials/erdos_1958_metric_properties_polynomials/problem_5.md` lines 16–20

Notation (p. 125): $f$ is a monic polynomial (1), $E$ the set where $|f|<1$
and $D$ the open unit disk.

**Problem 5** (p. 139). "If all the $z_\nu$ lie in $D$, does there exist a
path of length less than 2 which lies in $E$ and joins two of the $z_\nu$?"

Source `wiki/problems/polynomials/E1041/claims/2026_09_07_ani.md` lines 37–40

**Claim.** There is a monic polynomial $f$ of degree seven with all roots in
the open unit disk such that no path of length less than $2$ inside
$\{z:\lvert f(z)\rvert<1\}$ connects two of its roots, so the answer to
[[problems/polynomials/E1041/_index|Problem 1041]] is no.

# Proposed result page at `library/polynomials/cook_2026_erdos_1041_lean/erdos_1041.md`

---
name: polynomials/cook_2026_erdos_1041_lean/erdos_1041
title: A degree-seven counterexample to the short path question
desc: |
  For ani's polynomial at $s=10^{-6}$, every path between two distinct
  zeros inside the strict lemniscate has length greater than $2$,
  both in total variation and in Hausdorff measure of its image.
created: 2026-12-22T05:03:09Z
updated: 2026-12-22T05:03:09Z
---

***

**Statement.** Put $s=10^{-6}$, $\varepsilon=s^2$,
$\rho=1-s^{16}$ and $t=417/40$. Define

$$
\begin{aligned}
a&=-5+12t-3t^2-is,\\
b&=i(-4+4t+6t^2)+\tfrac95s,\\
c&=-t(-8+15t-2t^2)-\tfrac{162}{25}is,\\
F(z)&=z^7-1+\varepsilon^4(az^3-\bar a z^4)
            +\varepsilon^5(bz^2-\bar b z^5)
            +\varepsilon^6(cz-\bar c z^6),\\
f(z)&=\rho^7 F(z/\rho),\qquad
\Omega=\{z\in\mathbb C:|f(z)|<1\}.
\end{aligned}
$$

The polynomial $f$ is monic of degree seven. All its roots are simple
and lie in the open unit disk. For any two distinct roots, every
continuous path in $\Omega$ joining them has total variation strictly
greater than $2$. The parameter interval is $[0,1]$. Total variation
may be infinite.

Every connected subset of $\Omega$ containing two distinct roots of
$f$ has one-dimensional Hausdorff measure strictly greater than $2$.
This applies in particular to the image of each such path.

Consequently the following universal assertion is false. For every
$n\ge2$ and every monic complex polynomial of degree $n$ with all roots
in the open unit disk, some path inside its strict unit lemniscate
joins two root occurrences and has image of one-dimensional Hausdorff
measure less than $2$. Two occurrences may coincide in value only at
a multiple root.

**Source.** Will Cook's
[[polynomials/cook_2026_erdos_1041_lean/_index|Plectis formalization]]
of ani's example, under `lean/ErdosProblems/Erdos1041/Counterexample/`.
All names below are in `Erdos1041.Counterexample`.

- `Defs.lean`, lines 76–95, 107–113, 138–146, 226 and 231, gives the
  constants, the expanded polynomial `f`, `Omega` and `pathLength`.
  The coefficient of $z^k$ in $F$ is multiplied by $\rho^{7-k}$ in $f$.
- `Assembly.lean`, lines 319–326, states `erdos1041_counterexample`
  for total variation.
- `HausdorffLength.lean`, lines 283–286, states
  `erdos1041_counterexample_hausdorff` for preconnected sets containing
  the two distinct roots. Line 390 defines `fcLength`. Lines 449–453
  give `erdos1041_hausdorff_answer_false` for the universal assertion.

**Bears on.** This specialization of
[[../wiki/problems/polynomials/E1041/claims/2026_09_07_ani|ani's counterexample]]
answers
[[../wiki/problems/polynomials/E1041/_index|Problem 1041]]
under either convention for length. The result makes no assertion
about other parameter values.
