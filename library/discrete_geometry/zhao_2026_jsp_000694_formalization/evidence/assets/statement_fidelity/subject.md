# Mathematical subject for Problem 838

Frozen 2026-12-22T03:12:16Z. The verification guide is
`docs/verification.md`.

Source repository Drag0ndddd1118/jsp-000694-formalization at
`1c3a5374356c07bbdb8499d75fa7e12dd324e2fb`.
The selected statements in `JSP694/Main.lean` are

- `Erdos838.erdos_838.parts.ii` (lines 622–623)
- `Erdos838.c_star_pos_and_bounds` (lines 626–628)
- `Erdos838.erdos_838.parts.i` (lines 641–642)

The comparison files for the source card are
`evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`.
The challenge imports Mathlib and uses placeholders for the proofs.

Source wiki/problems/discrete_geometry/E0838/_index.md lines 26–32

**Statement.** Let $f(n)$ be maximal such that any $n$ points in $\mathbb{R}^2$,
with no three on a line, determine at least $f(n)$ different convex subsets.
Estimate $f(n)$ - in particular, does there exist a constant $c$ such that

$$
\lim \frac{\log f(n)}{(\log n)^2}=c?
$$

Source wiki/problems/discrete_geometry/E0838/claims/2026_12_12_howe_huffman_kohlmeyer_kruer.md lines 37–43

**Claim.** For $f(n)$ in
[[problems/discrete_geometry/E0838/_index|Problem 838]],
Howe, Huffman, Kohlmeyer and Kruer claim a positive limit $c_*$ for
$\log_2 f(n)/(\log_2 n)^2$. They also claim an upper bound
$c_*(\log_2 n)^2+O((\log_2 n)^{19/10})$ for $\log_2 f(n)$. This answers the
limit question and gives a logarithmic asymptotic without evaluating the
constant. The authors credit ChatGPT and Codex with assistance.

Source wiki/problems/discrete_geometry/E0838/claims/2026_12_12_howe_huffman_kohlmeyer_kruer.md lines 50–57

**Formalization.** Qin Zhao's Lean development follows the manuscript.
It states
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|existence]]
and
[[../library/discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds|positive bounds]]
for the natural-log limit $c=c_*/\ln 2$. The formalization concerns the
limit and its bounds. No formal proof of the one-sided error estimate is
claimed here.

Source library/discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii.md lines 19–27

**Statement.** For a finite set $P$ of points of the Euclidean plane, count
all $S\subseteq P$ such that $a\notin\operatorname{conv}(S\setminus\{a\})$
for every $a\in S$. Let $f(n)$ be the infimum of this count over sets $P$
of $n$ points with no three distinct points collinear. The theorem states
that some real $c$ satisfies

$$
\lim_{n\to\infty}\frac{\ln f(n)}{(\ln n)^2}=c.
$$

Source library/discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds.md lines 18–20

**Statement.** Let $c$ be the witness chosen for the
[[discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|limit of $\ln f(n)/(\ln n)^2$]].
The development states that $1/(8\ln 2)\le c\le 1/\ln 2$.

Source library/discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/theorem_1.md lines 19–31

**Statement.** Minimize over $n$ points in the plane with no three collinear.
Write $f(n)$ for the minimum number of subsets in which every member lies
outside the convex hull of the other members. This counts the empty set,
singletons and pairs. The hull may contain points of the ambient set outside
the subset. Write $L=\log_2 n$. The authors claim that for some $c_*>0$,

$$
\lim_{n\to\infty}\frac{\log_2 f(n)}{L^2}=c_*,
\qquad
\log_2 f(n)\le c_*L^2+O(L^{19/10}).
$$

Only the upper error bound has this exponent.
