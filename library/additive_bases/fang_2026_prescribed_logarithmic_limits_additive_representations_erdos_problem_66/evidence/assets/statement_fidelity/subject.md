# Mathematical subject for Problem 66

Frozen 2026-12-22T02:38:51Z.

Registry PALOMAR-2026-12-14-000045-v1. Repository F1Justin/MathLab at c10dd69e2898d285a6b277aa6172b3d72cf417b5. Archive member Challenge.lean.

Targets Erdos66.prescribed_ncard, Erdos66.sumRep_eq_ncard, Erdos66.prescribed_sumRep, Erdos66.erdos_66, Erdos66.prescribed_unordered, Erdos66.prescribed_strict.

Source wiki/problems/additive_bases/E0066/_index.md lines 25–31

**Statement.** Is there $A\subseteq \mathbb{N}$ such that

$$
\lim_{n\to \infty}\frac{1_A\ast 1_A(n)}{\log n}
$$

exists and is $\neq 0$?

Source wiki/problems/additive_bases/E0066/claims/2026_12_12_fang.md lines 36–39

**Claim.** For every real $c>0$, Chengyi Fang claims that one infinite set
$A$ of positive integers satisfies $(1_A\ast1_A)(n)\sim c\log n$ as
$n\to\infty$ through all integers. The count is ordered, including a
diagonal pair once.

Source library/additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/theorem_1.md lines 17–25

**Statement.** For every real $c>0$ there exists a set $A$ of positive
integers such that, as $n$ tends to infinity through all integers,

$$
r_A(n)=\#\{(a,b)\in A^2:a+b=n\}=(c+o(1))\log n.
$$

The logarithm is natural. The order of the summands matters and a diagonal
pair contributes one. The asymptotic would force $A$ to be infinite.
